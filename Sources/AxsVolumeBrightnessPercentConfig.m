#import "AxsVolumeBrightnessPercentConfig.h"
#import "AxsVolumeBrightnessPercentPreferences.h"

@interface AxsVolumeBrightnessPercentConfig ()
@property (atomic, copy) NSDictionary *snapshot;
@property (nonatomic, strong) dispatch_queue_t reloadQueue;
@end

static void axs_volumebrightnesspercent_preferencesDidChange(CFNotificationCenterRef center, void *observer,
                                          CFStringRef name, const void *object, CFDictionaryRef info) {
    AxsVolumeBrightnessPercentConfig *config = (__bridge AxsVolumeBrightnessPercentConfig *)observer;
    dispatch_async(config.reloadQueue, ^{
        [config axs_volumebrightnesspercent_reload];
    });
}

@implementation AxsVolumeBrightnessPercentConfig

+ (instancetype)axs_volumebrightnesspercent_shared {
    static AxsVolumeBrightnessPercentConfig *instance;
    static dispatch_once_t onceToken;
    dispatch_once(&onceToken, ^{
        instance = [[self alloc] init];
    });
    return instance;
}

- (instancetype)init {
    self = [super init];
    if (self) {
        _reloadQueue = dispatch_queue_create("com.axs.volumebrightnesspercent.preferences", DISPATCH_QUEUE_SERIAL);
        [self axs_volumebrightnesspercent_reload];
        CFNotificationCenterAddObserver(CFNotificationCenterGetDarwinNotifyCenter(),
            (__bridge const void *)self, axs_volumebrightnesspercent_preferencesDidChange,
            (__bridge CFStringRef)AxsVolumeBrightnessPercentPreferencesChanged, NULL,
            CFNotificationSuspensionBehaviorDeliverImmediately);
        // Close the window between the first read and observer registration.
        dispatch_async(_reloadQueue, ^{ [self axs_volumebrightnesspercent_reload]; });
    }
    return self;
}

- (void)axs_volumebrightnesspercent_reload {
    self.snapshot = axs_volumebrightnesspercent_readPreferences();
    dispatch_async(dispatch_get_main_queue(), ^{
        [[NSNotificationCenter defaultCenter] postNotificationName:AxsVolumeBrightnessPercentPreferencesChanged object:self];
    });
}

- (id)axs_volumebrightnesspercent_valueForKey:(NSString *)key defaultValue:(id)defaultValue {
    return self.snapshot[key] ?: defaultValue;
}

- (BOOL)axs_volumebrightnesspercent_isEnabled {
    id value = [self axs_volumebrightnesspercent_valueForKey:@"enabled" defaultValue:@(NO)];
    return [value isKindOfClass:[NSNumber class]] ? [value boolValue] : NO;
}

- (void)dealloc {
    CFNotificationCenterRemoveEveryObserver(CFNotificationCenterGetDarwinNotifyCenter(),
                                            (__bridge const void *)self);
}

@end
