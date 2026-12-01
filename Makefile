DEBUG = 0
FINALPACKAGE = 1

ARCHS = arm64 arm64e

# Share the SDK and deployment targets with the PreferenceBundle.
include AxsVolumeBrightnessPercentBuild.mk
include $(THEOS)/makefiles/common.mk

TWEAK_NAME = AxsVolumeBrightnessPercent
AxsVolumeBrightnessPercent_FILES = $(wildcard Hooks/*.xm Sources/*.m)
AxsVolumeBrightnessPercent_CFLAGS = -fobjc-arc -I./Headers -I./Sources
AxsVolumeBrightnessPercent_FRAMEWORKS = UIKit Foundation CoreFoundation
AxsVolumeBrightnessPercent_LIBRARIES = substrate

include $(THEOS_MAKE_PATH)/tweak.mk

SUBPROJECTS += AxsVolumeBrightnessPercentPrefs
include $(THEOS_MAKE_PATH)/aggregate.mk
