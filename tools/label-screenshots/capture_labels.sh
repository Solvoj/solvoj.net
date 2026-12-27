#!/bin/bash
# Label cards for the website, captured like design/screenshots/capture.sh.
set -euo pipefail
source "${IMB_REPO:-../imb-reader-android}/tools/emulator/lib.sh"
SHOTS="$1"
demo() { "$ADB" shell am broadcast -a com.android.systemui.demo -e command "$@" > /dev/null; }
restore() { "$ADB" shell wm size reset; demo exit; "$ADB" shell cmd connectivity airplane-mode disable; }
trap restore EXIT
"$ADB" root > /dev/null; "$ADB" wait-for-device
"$ADB" shell wm size 1080x1920
"$ADB" shell settings put global sysui_demo_allowed 1
"$ADB" shell cmd connectivity airplane-mode enable
demo enter
demo clock -e hhmm 0941
demo battery -e level 100 -e plugged false
demo network -e wifi show -e level 4 -e fully true
demo network -e airplane hide
demo notifications -e visible false
"$ADB" shell device_config set_sync_disabled_for_tests persistent
"$ADB" shell device_config put privacy camera_mic_icons_enabled false
"$ADB" shell cmd uimode night no > /dev/null

card() { # scene, fake text, shot name
    feed "$1"; clear_log
    "$ADB" shell am force-stop "$PKG"
    "$ADB" shell pm clear "$PKG" > /dev/null
    "$ADB" shell pm grant "$PKG" android.permission.CAMERA
    "$ADB" shell am start -n "$PKG/.ImbReaderMainActivity" --ez fakeTorch true --es fakePro owned --es fakeLabel "'$2'" > /dev/null
    wait_text "Scan next" 60
    pause 2
    shot "$3"
}
# A Data Matrix the emulator reads for real: no fakeLabel, a true outline.
real() { # scene, shot name
    feed "$1"; clear_log
    "$ADB" shell am force-stop "$PKG"
    "$ADB" shell pm clear "$PKG" > /dev/null
    "$ADB" shell pm grant "$PKG" android.permission.CAMERA
    "$ADB" shell am start -n "$PKG/.ImbReaderMainActivity" --ez fakeTorch true --es fakePro owned > /dev/null
    wait_text "Scan next" 60
    pause 2
    shot "$2"
}
real 18_immb_label immb
tap_text "Full details"; wait_text "Barcode" 20; pause 1.5; shot immb-details
${ONLY_IMMB:+exit 0}
card 15_tray_label 202602421123456000000451 tray
tap_text "Full details"; wait_text "Barcode" 20; pause 1.5; shot tray-details
card 16_pallet_placard 99M123456ABC123456789 pallet
card 17_s10_registered RR123456785US s10
card 14_package_label '420202600004~9205590123456712345670' package
tap_text "Full details"; wait_text "Barcode" 20; pause 1.5; shot package-details
