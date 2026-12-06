# Before you submit to the App Store: checklist (facts checked 2026-12-06)

To keep a copy: on a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save. Apple decides every review; this list doesn't promise approval.

## Only you can do these
- [ ] A Mac with Xcode. Xcode 27.2 needs macOS Tahoe 26.6 or later (Apple, checked 2026-12-06).
- [ ] Join the Apple Developer Program with your own Apple account: "$99 annual membership" when checked, 2026-12-06.
- [ ] Your own identifier in place of com.example.tiptally.
- [ ] Test on your own iPhone. Claude "can't control a physical iPhone or iPad" (Anthropic).

## Apple's App Review Guidelines (Last Updated: October 16, 2026)
- [ ] 2.1: a final version, "tested on-device for bugs and stability", with no placeholder text. "We will reject incomplete app bundles and binaries that crash or exhibit obvious technical problems."
- [ ] 2.1: if the app has a login, give App Review a demo account.
- [ ] 4.2: "If your app is not particularly useful, unique, or "app-like," it doesn't belong on the App Store." Give yours a reason to exist.
- [ ] 4.3(b): "Don't submit apps that are indistinguishable from what's already widely available."
- [ ] 4.3(a): "Don't create multiple Bundle IDs of the same app".
- [ ] 5.1.1(i): a link to your privacy policy in App Store Connect and inside the app.
- [ ] 5.1.2(i): if personal data goes to anyone else, "including with third-party AI", disclose it clearly and "obtain explicit permission before doing so".

## Upload (Apple's docs)
- [ ] Add the app in App Store Connect.
- [ ] In Xcode: Product, then Archive. In the Organizer window, select Archives and click Distribute App. Validate App checks it first without submitting.
- [ ] Wait for the email: the build "needs to be processed in Apple's system before it appears in App Store Connect".

## TestFlight
- [ ] Internal testers first, then external testers: "invite up to 10,000 external testers".
- [ ] External testing needs your "first build already approved by App Review for TestFlight".

## Submit
- [ ] Submit for review in App Store Connect. Apple decides.
- [ ] From April 2027, iPhone apps must be built with the iOS and iPadOS 27 SDK or later and target iOS 15 or later (Apple, checked 2026-12-06).

## If Claude tests in the simulator
- [ ] Claude Code Desktop's iOS Simulator pane is in public beta on macOS, on Pro, Max, Ultra, Team and Enterprise plans (not Enterprise organizations with a HIPAA configuration).
- [ ] Anthropic: "It isn't available if you use a third-party provider."
- [ ] "Claude's screenshots of the device are sent to Anthropic": don't sign in to real accounts on a device Claude uses.

Sources: developer.apple.com/app-store/review/guidelines ; developer.apple.com/programs ; developer.apple.com/support/xcode ; developer.apple.com/documentation/xcode/distributing-your-app-for-beta-testing-and-releases ; developer.apple.com/help/app-store-connect/manage-builds/upload-builds ; developer.apple.com/testflight ; developer.apple.com/ios/submit ; code.claude.com/docs/en/desktop-ios-simulator
