import importlib.util,sys,types,unittest
from pathlib import Path
from unittest.mock import Mock,patch
ROOT=Path(__file__).resolve().parents[1]
class TrailerSetup(unittest.TestCase):
    def setUp(self):
        self.xbmc=types.SimpleNamespace(executebuiltin=Mock())
        self.dialog=Mock()
        self.status=types.SimpleNamespace(FLIX='plugin.video.mdm.flix',ADDONS={'plugin.video.mdm.flix':'MDM Flix'})
        package=types.ModuleType('mdmconf');package.__path__=[str(ROOT/'resources/lib/mdmconf')]
        with patch.dict(sys.modules,{'xbmc':self.xbmc,'xbmcgui':types.SimpleNamespace(Dialog=lambda:self.dialog),
                                    'mdmconf':package,'mdmconf.status':self.status}):
            spec=importlib.util.spec_from_file_location('mdmconf.ui',ROOT/'resources/lib/mdmconf/ui.py')
            self.ui=importlib.util.module_from_spec(spec);spec.loader.exec_module(self.ui)
    def test_trailer_setup_opens_flixs_own_validated_flow(self):
        self.assertTrue(self.ui.dispatch('trailers',{'addons':{'plugin.video.mdm.flix':{'state':'enabled'}}}))
        self.xbmc.executebuiltin.assert_called_once_with('RunPlugin(plugin://plugin.video.mdm.flix/?action=trailer_setup)')
    def test_disabled_flix_is_reported_without_launching_an_unavailable_script(self):
        self.assertFalse(self.ui.dispatch('trailers',{'addons':{'plugin.video.mdm.flix':{'state':'disabled'}}}))
        self.xbmc.executebuiltin.assert_not_called();self.dialog.ok.assert_called_once()
if __name__=='__main__':unittest.main()
