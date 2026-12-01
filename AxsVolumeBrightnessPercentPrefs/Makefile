include ../AxsVolumeBrightnessPercentBuild.mk
include $(THEOS)/makefiles/common.mk

BUNDLE_NAME = AxsVolumeBrightnessPercentPrefs
AxsVolumeBrightnessPercentPrefs_FILES = $(wildcard *.m)
AxsVolumeBrightnessPercentPrefs_CFLAGS = -fobjc-arc -I../Sources
AxsVolumeBrightnessPercentPrefs_FRAMEWORKS = UIKit Foundation CoreFoundation
AxsVolumeBrightnessPercentPrefs_PRIVATE_FRAMEWORKS = Preferences
AxsVolumeBrightnessPercentPrefs_INSTALL_PATH = /Library/PreferenceBundles

include $(THEOS_MAKE_PATH)/bundle.mk
