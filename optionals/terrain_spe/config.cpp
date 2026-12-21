#include "script_component.hpp"

class CfgPatches {
    class ADDON {
        name = COMPONENT_NAME;
        units[] = {};
        weapons[] = {};
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {"acre_main", "WW2_SPE_Assets_c_Vehicles_ZZZ_LastLoaded_c"};
        skipWhenMissingDependencies = 1;
        author = ECSTRING(main,Author);
        authors[] = {"Heavy Ordnance Works", "drofseh"};
        url = ECSTRING(main,URL);
        VERSION_CONFIG;
    };
};

class CfgAcreWorlds {
    class SPE_mortain {
        wrp = QPATHTOF(SPE_mortain.fakewrp);
    };
    class SPE_normandy {
        wrp = QPATHTOF(SPE_normandy.fakewrp);
    };
};
