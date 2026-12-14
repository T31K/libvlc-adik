# libvlc-adik

libVLC for Android **3.6.5** (VLC 3.0.22) with one extra patch, used by ADIK TV.

## The patch

[`patches/0021-mediacodec-accept-allwinner-decoders-for-hevc-main10.patch`](patches/)

Allwinner TV boxes (H313/H616, e.g. "T95") list only HEVC **Main** in their MediaCodec
profile levels, though the chip decodes **Main 10** in hardware. Stock VLC trusts the list,
skips the chip for 10-bit HEVC and decodes on the CPU, which is far too slow there: the
picture freezes. The patch lets `OMX.allwinner.*` decoders through, the same way VLC
already does for `OMX.LUMEVideoDecoder`.

## Build

GitHub Actions (`.github/workflows/build.yml`) builds it in VideoLAN's own image
(`registry.videolan.org/vlc-debian-android-3.0`) with VideoLAN's prebuilt contribs, for
`arm64-v8a` and `armeabi-v7a`. Pushing a `v*` tag publishes the AAR as a release asset.

## Use

Download `libvlc-adik-3.6.5.aar` from the latest release into the app's `libs/` and replace
`org.videolan.android:libvlc-all:3.6.5` with:

```kotlin
implementation(files("libs/libvlc-adik-3.6.5.aar"))
implementation("androidx.annotation:annotation:1.9.1")
implementation("androidx.legacy:legacy-support-v4:1.0.0")
```

## License

VLC and libVLC are © VideoLAN and contributors. libVLC is LGPL-2.1-or-later; this build uses
VideoLAN's default (GPL) contrib set. Sources: https://code.videolan.org/videolan/vlc,
https://code.videolan.org/videolan/libvlcjni, https://code.videolan.org/videolan/vlc-android.
