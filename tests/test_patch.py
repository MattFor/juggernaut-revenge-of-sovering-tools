import importlib.machinery
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "bin/armbat-android17-patch"
loader = importlib.machinery.SourceFileLoader("armbat_patch", str(SCRIPT))
spec = importlib.util.spec_from_loader("armbat_patch", loader)
assert spec is not None
mod = importlib.util.module_from_spec(spec)
loader.exec_module(mod)


class ArmbatPatchTests(unittest.TestCase):
	def test_removes_get_display_no_verify_only(self):
		sample = (
			".method public getDisplay()Landroid/view/Display;\n"
			"    .locals 0\n"
			"    return-object p0\n"
			".end method\n\n"
			".method public final getDisplayNoVerify()Landroid/view/Display;\n"
			"    .locals 0\n"
			"    invoke-direct {p0}, Ldev/armbat/GuestLauncher$GuestContext;->getGuestDisplay()Landroid/view/Display;\n"
			"    move-result-object p0\n"
			"    return-object p0\n"
			".end method\n\n"
			".method public getResources()Landroid/content/res/Resources;\n"
			"    return-object p0\n"
			".end method\n"
		)
		out = mod.strip_get_display_no_verify(sample)
		self.assertNotIn("getDisplayNoVerify", out)
		self.assertIn("getDisplay()", out)
		self.assertIn("getResources()", out)

	def test_refuses_missing_method(self):
		with self.assertRaises(SystemExit) as ctx:
			mod.strip_get_display_no_verify(".method public getDisplay()Landroid/view/Display;\n.end method\n")
		self.assertIn("not found", str(ctx.exception))


if __name__ == "__main__":
	unittest.main()
