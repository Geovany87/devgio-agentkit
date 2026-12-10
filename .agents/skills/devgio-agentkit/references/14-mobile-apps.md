# Mobile apps: PWA, Capacitor, Expo/React Native and native

Checked 2026-12-09. Re-check versions before relying on them.

Confidence tags follow `11-research-evidence.md`. Dated facts come from the DevGio dated-claims note of 2026-12-09 (`docs/research/2026-12-09-v1.1-dated-claims.md` in the plugin repo). Store policy details are UNVERIFIED unless tagged.

## Choose the approach
Start with the cheapest option that meets the need. Ask: must it be in the app stores? Which device features? Offline? Who maintains it?

| Option | Pick when | Watch out for |
|---|---|---|
| PWA (installable website) | Site-like app, install from the browser, offline pages, no store listing needed | Platform limits on push and background work differ by browser and OS (UNVERIFIED; check current docs) |
| Capacitor | An existing web app needs a store listing and a few native features (camera, files, share) | The UI is still a web view; each native plugin must be maintained |
| Expo / React Native | Native UI, one TypeScript codebase, a JS team | Expo SDK and React Native versions must match; native module support |
| Native Swift/SwiftUI and Kotlin/Compose | Heavy platform APIs, top performance, widgets or wearables | Two codebases and two skill sets |

For web front-end work inside any option, follow `13-javascript-web-engineering.md`.

## Pin to the official compatibility matrix
- An Expo SDK fixes the React Native and React versions. Upgrade Expo SDK and React Native together, never React Native alone.
- Expo SDK 58 pairs with React Native 0.88 and React 19.3.0, per the Expo docs [V1].
- React Native 0.89 "arrives with Expo SDK 59", per the React Native blog [V1]. Do not pair 0.89 with SDK 58.
- Expo apps: stay on SDK 58 / RN 0.88 until SDK 59 is released and its version table lists 0.89. Try 0.89 earlier only on a non-production branch.
- Bare React Native apps: use the official Upgrade Helper diff between your version and the target.
- Pin exact versions, commit the lockfile, and record Xcode, Android SDK, JDK and Node versions in CI or the build profile.

## React Native 0.89 upgrade notes
Released 2026-12-09 [V2]. A breaking release.
- New CLI apps use Swift Package Manager by default; `--skip-spm` opts out; CocoaPods still works [V2].
- Bridgeless is always on. More legacy architecture APIs are removed on Android and iOS, including the legacy iOS `RCTNativeAnimatedModule` [V2]. Check every native module for New Architecture support.
- The Shared Animation Backend is on by default; layout props can use `useNativeDriver: true` [V2].
- New globals `structuredClone` and `DOMException`; new `useAppState` hook [V2].
- Metro 0.88. DevTools adds a Frames track, WebSocket events in the Network panel and React DevTools 8 with a Suspense panel [V2].
- `blurOnSubmit` is removed (use `submitBehavior`); `@react-native/assets-registry` is removed; Android `targetSdk` is 37; 0.86.x is no longer supported [V1].
- Bundles React 19.3.0 and Kotlin 2.3.21 [V1].
- UNVERIFIED (not confirmed in docs/research/2026-12-09-v1.1-dated-claims.md): list and safe-area padding changes, NDK and minimum Kotlin changes, JNI codegen regeneration. Read the blog before acting on them.

Upgrade steps: confirm current RN and Expo versions; open a worktree; list native modules and their 0.89 status; apply the Upgrade Helper diff; clean-build iOS and Android; run the device matrix below; ship to TestFlight and an internal Play track first; roll back if crash rate or a core flow gets worse.

## iOS specifics
- Signing: certificates, provisioning profiles and App Store Connect API keys live in a secret store or the build service's credential store. Never commit `.p12` or `.mobileprovision` files.
- Permissions: a clear purpose string in `Info.plist` for each sensitive API; ask at the moment of use, not at launch.
- Privacy manifest (`PrivacyInfo.xcprivacy`), required-reason APIs and the App Store privacy labels: requirements are UNVERIFIED here. Check Apple's current docs at submission time.
- Test VoiceOver, Dynamic Type, Reduce Motion and dark mode.

## Android specifics
- Signing: keep the upload keystore and its passwords in the secret store, with an offline backup. Play App Signing details are UNVERIFIED here.
- Target SDK: RN 0.89 sets 37 [V1]. Google Play's current minimum target level and deadline are UNVERIFIED; check before submission.
- Runtime permissions, including notifications, requested only when needed.
- The Play Data safety form must match what the app and every SDK actually collect (form details UNVERIFIED).
- Test TalkBack, large font scale, back gesture and dark mode.

## Data and security
- Authorization stays on the server. Device state is never proof of access.
- Sensitive data in Keychain or Keystore-backed storage; no API secrets in the app bundle.
- Offline queue with idempotency keys, retries with backoff and a written conflict rule. Sign-out purges local data.
- Deep links use an allowlist; push payloads carry no personal data.

## Release and store checklist
- [ ] Clean-checkout builds succeed for iOS and Android; version and build numbers bumped.
- [ ] Signing credentials come from the secret store.
- [ ] Permission prompts and privacy disclosures match real data collection, including third-party SDKs.
- [ ] Store listing, screenshots, privacy policy URL and support URL ready.
- [ ] Crash reporting on, with personal data scrubbed.
- [ ] Deep links, push, offline, poor network, background and resume, and sign-out purge tested.
- [ ] Accessibility pass done on both platforms.
- [ ] Phased rollout with crash and error thresholds, and a rollback plan. Over-the-air JS updates only for changes compatible with the installed native binary and within store rules (rules UNVERIFIED).
- [ ] The owner approves each store submission. Publishing is an owner action.

## Device test matrix
| Device class | Why |
|---|---|
| Oldest supported iPhone on the oldest supported iOS | Performance floor, older APIs |
| Current iPhone on the current iOS | New OS behavior |
| Low-end Android on the oldest supported version | Memory, speed, older APIs |
| Current Pixel or mainstream Android on the current version | New permission and target SDK behavior |
| Tablet (only if supported) | Layout and rotation |

Run on each: fresh install and upgrade install, cold start, navigation, offline, permissions, push, deep links, screen reader, large text, dark mode. Use real hardware for camera, biometrics, push and performance.

## Route to agents
| Need | Agent |
|---|---|
| Build, upgrade or package the app | `mobile-app-engineer` |
| PWA or web views: WCAG 2.2 AA, Core Web Vitals, flows | `frontend-a11y-verifier` |
| Final verification gate | `qa-release-verifier` |
| Re-check store policies and versions | `research-intelligence-analyst` |

## Sources
- https://reactnative.dev/blog/2026/12/09/react-native-0.89 (2026-12-09, V2 with the GitHub release; checked 2026-12-09)
- https://api.github.com/repos/facebook/react-native/releases/tags/v0.89.0 (published 2026-12-09; checked 2026-12-09)
- https://docs.expo.dev/versions/v58.0.0/ (no release date shown, V1; checked 2026-12-09)
- Apple and Google Play store policy pages: not checked this cycle (UNVERIFIED). Read https://developer.apple.com/app-store/review/guidelines/ and https://support.google.com/googleplay/android-developer/ before submitting.
