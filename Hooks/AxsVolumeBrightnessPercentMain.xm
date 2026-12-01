#import <UIKit/UIKit.h>
#import "AxsVolumeBrightnessPercentConfig.h"
#import "AxsVolumeBrightnessPercentPrivate.h"

// This sample matches the default SpringBoard filter. Replace both together.
%hook SpringBoard

- (void)applicationDidFinishLaunching:(id)application {
    %orig;
    if (![[AxsVolumeBrightnessPercentConfig axs_volumebrightnesspercent_shared] axs_volumebrightnesspercent_isEnabled]) {
        return;
    }
    // Add the plugin's launch behavior here.
}

%end

%ctor {
    @autoreleasepool {
        // Readers load a snapshot; they never write default preferences.
        [AxsVolumeBrightnessPercentConfig axs_volumebrightnesspercent_shared];
    }
}
