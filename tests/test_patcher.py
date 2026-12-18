"""Mutating file workflow tests with tiny synthetic input, no game files."""
import hashlib,importlib.util,json,struct,tempfile,unittest,zlib
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('patcher',ROOT/'patcher/patcher.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
sha=lambda b:hashlib.sha256(b).hexdigest()

class PatcherTests(unittest.TestCase):
    def test_release_manifest_and_payload(self):
        patcher=module.Patcher(ROOT)
        self.assertEqual(patcher.manifest['version'],module.VERSION)
        self.assertEqual(patcher.manifest['disc_id'],'T-13303G V1.000')
        self.assertEqual(len(patcher.payload()),patcher.manifest['patch']['ranges'])
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
        self.bundle=self.root/'bundle';(self.bundle/'payload').mkdir(parents=True);self.source=self.root/'일본판 원본';self.source.mkdir()
        self.a=b'A'*2352+b'B'*2352;self.b=b'UNCHANGED AUDIO';self.target=self.a[:2352]+b'C'*2352
        (self.source/'Track 1.bin').write_bytes(self.a);(self.source/'Track 2.bin').write_bytes(self.b)
        self.cue=self.source/'게임.cue';self.cue.write_text('\ufeffFILE "Track 1.bin" BINARY\n TRACK 01 MODE1/2352\n INDEX 01 00:00:00\nFILE "Track 2.bin" BINARY\n TRACK 02 AUDIO\n INDEX 00 00:00:00\n INDEX 01 00:02:00\n',encoding='utf-8')
        self.raw=module.MAGIC+struct.pack('>IQI',1,2352,2352)+b'C'*2352
        self.manifest=dict(version='V1.1-R2',tracks=[dict(source_name=n,source_bytes=len(a),source_sha256=sha(a),target_name=n.replace(' ','-'),target_bytes=len(b),target_sha256=sha(b)) for n,a,b in [('Track 1.bin',self.a,self.target),('Track 2.bin',self.b,self.b)]],cue=dict(name='Gundam-KR.cue',text='generated cue\n',sha256=sha(b'generated cue\n')))
        self.store(self.raw);self.patcher=module.Patcher(self.bundle);self.output=self.root/'한국어 결과'
    def store(self,raw):
        packed=zlib.compress(raw);(self.bundle/'payload/data.z').write_bytes(packed)
        self.manifest['patch']=dict(file='data.z',sha256=sha(packed),uncompressed_bytes=len(raw),uncompressed_sha256=sha(raw),ranges=1)
        (self.bundle/'payload/manifest.json').write_text(json.dumps(self.manifest))
    def test_exact_output_and_source_preserved(self):
        result=self.patcher.apply(self.cue,self.output)
        self.assertEqual(result['status'],'ok');self.assertEqual((self.output/'Track-1.bin').read_bytes(),self.target)
        self.assertEqual((self.output/'Track-2.bin').read_bytes(),self.b);self.assertEqual((self.source/'Track 1.bin').read_bytes(),self.a)
        self.assertEqual((self.output/'Gundam-KR.cue').read_bytes(),b'generated cue\n');self.assertTrue((self.output/'patch-result.json').exists())
    def test_existing_output_never_overwritten(self):
        self.output.mkdir();sentinel=self.output/'keep.txt';sentinel.write_text('keep')
        with self.assertRaises(module.PatchError):self.patcher.apply(self.cue,self.output)
        self.assertEqual(sentinel.read_text(),'keep')
    def test_wrong_source_same_size_rejected(self):
        (self.source/'Track 1.bin').write_bytes(b'X'*len(self.a))
        with self.assertRaises(module.PatchError):self.patcher.apply(self.cue,self.output)
        self.assertFalse(self.output.exists())
    def test_already_patched_rejected(self):
        (self.source/'Track 1.bin').write_bytes(self.target)
        with self.assertRaisesRegex(module.PatchError,'이미 한글'):self.patcher.apply(self.cue,self.output)
    def test_missing_and_corrupt_audio_rejected(self):
        audio=self.source/'Track 2.bin';audio.rename(self.source/'audio.bak')
        with self.assertRaisesRegex(module.PatchError,'파일이 없습니다'):self.patcher.validate(self.cue)
        audio.write_bytes(b'Z'*len(self.b))
        with self.assertRaisesRegex(module.PatchError,'Track 2 SHA'):self.patcher.validate(self.cue)
    def test_wrong_cue_layout_rejected(self):
        self.cue.write_text(self.cue.read_text('utf-8').replace('00:02:00','00:01:00'),encoding='utf-8')
        with self.assertRaisesRegex(module.PatchError,'시작 위치'):self.patcher.validate(self.cue)
    def test_corrupt_payload_rejected(self):
        (self.bundle/'payload/data.z').write_bytes(b'broken')
        with self.assertRaisesRegex(module.PatchError,'손상'):self.patcher.apply(self.cue,self.output)
    def test_out_of_bounds_payload_rejected(self):
        self.store(module.MAGIC+struct.pack('>IQI',1,len(self.a)-1,2352)+b'C'*2352)
        with self.assertRaisesRegex(module.PatchError,'범위'):module.Patcher(self.bundle).payload()
    def test_disk_full_does_not_leave_partial_output(self):
        with patch.object(module.shutil,'disk_usage',return_value=type('Usage',(),{'free':0})()):
            with self.assertRaisesRegex(module.PatchError,'공간'):self.patcher.apply(self.cue,self.output)
        self.assertFalse(self.output.exists());self.assertFalse(list(self.root.glob('.ssgundam-v11-*')))
    def test_failed_target_hash_cleans_staging(self):
        self.patcher.manifest['tracks'][0]['target_sha256']='0'*64
        with self.assertRaisesRegex(module.PatchError,'결과의 SHA'):self.patcher.apply(self.cue,self.output)
        self.assertFalse(self.output.exists());self.assertFalse(list(self.root.glob('.ssgundam-v11-*')))

if __name__=='__main__':unittest.main()
