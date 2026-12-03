# Push — choosing an audience and a provider

[← Back to the notifications reference](./notifications.md)

`notifications.md` lists every push method with its verb, path and scope. Two
of them take a body whose shape the server picks from a discriminator inside
that body, which the signature cannot show. This page covers those two.

Everything here is asserted in `tests/hub/test_push.py`.

## Choosing who a campaign goes to

`create_push_campaign` reads the audience from `campaign["source"]`. Send that
field plus the audience's own fields:

| audience | `source` | own fields |
|---|---|---|
| everyone in the project | `allUsers` | `rolesNames`, `userTags` (both optional filters) |
| a named list of project users | `specifiedUsers` | `userRecipients` |
| a named list of account users | `accountUsers` | `userRecipients` |
| rows of a database collection | `collection` | `schemaName`, `fields` (the record fields that hold the recipient), `fieldType` (`User` or `Email`), optional `roleNames`, `languages` |
| raw device tokens | `devices` | `devices`: a list of `{ token, deliveryFamily }`, `deliveryFamily` one of `Ios`, `Android`, `Chrome`, `Safari`, `Expo` |

Every target also takes `templateId` and `integrationId` (both required —
`integrationId` is the push provider, from `get_push_integrations`), and the
optional `language`, `notes`, `campaignTime` (Unix seconds) and `mappedTokens`. Note the
spelling: `rolesNames` on `allUsers`, but `roleNames` on `collection` — the
gateway names them differently.

```python
client.hub.notifications.create_push_campaign(
    campaign={
        "source": "allUsers",
        "templateId": "tpl_123",
        "integrationId": "int_push",
        "userTags": ["beta"],
    }
)
```

Send `source` as the name, not a number — the server reads it as a string.

`get_push_campaign_audience_count` takes the same `campaign` body and answers
how many devices and recipients the audience would reach, without creating or
sending anything (the template and send options are ignored). The answer's
`result` carries `devices`, `recipients`, `skippedUserIds` (users with no
device) and `isCapped` (the count stopped at the server's limit).

```python
count = client.hub.notifications.get_push_campaign_audience_count(
    campaign={"source": "allUsers", "userTags": ["beta"]}
)
```

## Choosing a push provider

`save_push_integration` works the same way, with `integration["provider"]`:

| provider | `provider` value | own fields |
|---|---|---|
| Fake (sandbox, never sends) | `Fake` | none |
| Android / Firebase | `AndroidFirebase` | `projectId`, `clientEmail`, `serviceAccountJson` |
| Apple APNs | `AppleApns` | `teamId`, `appBundleId`, `keyId`, `privateKey`, `isProduction` |
| Chrome extension | `ChromePush` | `extensionId` (a GUID), `vapidPublicKey`, `vapidPrivateKey`, optional `subject` |
| Chrome web | `ChromeWeb` | `vapidPublicKey`, `vapidPrivateKey`, optional `subject` |
| Edge web | `EdgeWeb` | `vapidPublicKey`, `vapidPrivateKey`, optional `subject` |
| Firefox web | `FirefoxWeb` | `vapidPublicKey`, `vapidPrivateKey`, optional `subject` |
| Safari | `SafariPush` | `websitePushId`, `certificateP12Base64`, `certificatePassword` |

Every provider also takes `integrationName` and `isEnabled`; send `integrationId`
to update an existing one. The Chrome extension value is `ChromePush`. The
generated types also list `CodeMashChromePlugin` and other `CodeMash*` values —
the server rejects those here with "Unsupported provider".

```python
client.hub.notifications.save_push_integration(
    integration={"provider": "Fake", "integrationName": "sandbox", "isEnabled": True}
)
```

Use `Fake` in tests and local development. It accepts a send and contacts no
push service, so nothing reaches a real device.

Failed recipients of a sent campaign are sent again with
`retry_failed_push_notifications("camp_1", idempotency_key=...)` — see
[notifications.md](./notifications.md#retrying-failed-recipients) for the
options and for the delivery state each notification row carries.

## Registering a device

A device is registered for one user. Send the device under `pushDeviceDto`
(`deviceOs` and `token` are required; `deviceId`, `brand`, `manufacturer`,
`modelName`, `deviceName`, `deviceType` are optional) plus `userId`:

```python
client.hub.notifications.register_device(
    userId="user_123",
    pushDeviceDto={"deviceOs": "iOS", "token": "<device token>"},
)
```

## Listing registered devices

`get_push_devices` returns the devices registered in the project, each with
the user it belongs to. Narrow it with `userId`, `deviceKey` (the provider
token) or `platform` (`ios`, `android`, `chrome`, `safari`, `expo`); a word
outside that list is refused rather than answered with an empty page.
`integrationId` keeps only the devices that push integration can deliver to
(its platform and kind of token; the Fake integration takes every device).

```python
devices = client.hub.notifications.get_push_devices(platform="ios")
```

Devices are stored inside their user, so a page is a page of **users** and
carries every matching device those users hold. Follow `hasMore` rather than
stopping at the first short page.

`get_push_device` takes one device id and answers with the device and its
owner:

```python
device = client.hub.notifications.get_push_device("pnd_123")
```

`delete_push_device` removes one device from whichever user holds it (an admin
route: the caller needs `push:delete` on `push:device:all`). The device then
gets no more push notifications; a user removes their own device from the app
instead.

```python
client.hub.notifications.delete_push_device("pnd_123")
```
