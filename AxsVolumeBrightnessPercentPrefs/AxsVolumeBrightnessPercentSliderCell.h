#pragma once

#import <Preferences/PSTableCell.h>
#import <Preferences/PSSpecifier.h>
#include <math.h>

@protocol AxsVolumeBrightnessPercentSliderCellHandler <NSObject>
- (double)axs_volumebrightnesspercent_sliderValueForSpecifier:(PSSpecifier *)specifier;
- (void)axs_volumebrightnesspercent_setSliderValue:(double)value specifier:(PSSpecifier *)specifier;
@end

@interface AxsVolumeBrightnessPercentSliderCell : PSTableCell
@property (nonatomic, weak) id<AxsVolumeBrightnessPercentSliderCellHandler> handler;
- (void)axs_volumebrightnesspercent_reloadState;
@end
