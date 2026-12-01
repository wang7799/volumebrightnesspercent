#pragma once

#import <Foundation/Foundation.h>

@interface AxsVolumeBrightnessPercentConfig : NSObject
+ (instancetype)axs_volumebrightnesspercent_shared;
- (BOOL)axs_volumebrightnesspercent_isEnabled;
- (id)axs_volumebrightnesspercent_valueForKey:(NSString *)key defaultValue:(id)defaultValue;
- (void)axs_volumebrightnesspercent_reload;
@end
