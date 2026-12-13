import pathlib, tempfile, subprocess, unittest

class ObjectFormatTests(unittest.TestCase):
    def test_format_matrix(self):
        def git(path,*args,ok=True):
            p=subprocess.run(["git","-C",str(path),*args],capture_output=True,text=True)
            self.assertEqual(p.returncode==0,ok,p.stderr)
            return p.stdout.strip()
        for server in ("sha1","sha256"):
            for client in ("sha1","sha256"):
                with self.subTest(server=server,client=client), tempfile.TemporaryDirectory() as tmp:
                    root=pathlib.Path(tmp); src=root/"source"; dst=root/"client"
                    src.mkdir(); dst.mkdir()
                    git(src,"init","--object-format="+server,"-q")
                    (src/"fixture").write_text("fixture")
                    git(src,"add","."); git(src,"-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","fixture")
                    sha=git(src,"rev-parse","HEAD"); tree=git(src,"rev-parse","HEAD^{tree}")
                    git(dst,"init","--object-format="+client,"-q")
                    self.assertEqual(git(dst,"rev-parse","--show-object-format"),client)
                    git(dst,"fetch",src.as_uri(),"HEAD",ok=server==client)
                    if server==client:
                        self.assertEqual(git(dst,"rev-parse","FETCH_HEAD"),sha)
                        git(dst,"checkout","--detach","FETCH_HEAD")
                        self.assertEqual(git(dst,"rev-parse","HEAD"),sha)
                        self.assertEqual(git(dst,"rev-parse","HEAD^{tree}"),tree)
                        git(dst,"fsck","--full")
                        self.assertEqual(git(dst,"status","--porcelain"),"")
