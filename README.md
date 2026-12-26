# Madar Jordan website

Open `index.html` in Safari. All 12 pages are static files and use relative links. The English/Arabic control changes the page direction and carries the selected language between pages. The eight case studies attribute the source work to S. M. Dudin; Madar's involvement is explicitly unconfirmed.

## Inquiry delivery

The delivered configuration is **demo mode**. It simulates submission locally without sending or storing the entered details. The interface says so. No production inquiry service is configured.

`inquiry-config.js` contains the public configuration. To connect a production service, set `mode: 'live'` and `endpoint: 'https://your-service.example/inquiries'`. Keep credentials on that server. The endpoint must validate incoming data, enforce rate limits and origin policy, and handle delivery or storage under the owner's privacy policy. It must accept JSON fields `name`, `email`, `interest`, `message`, `website` (honeypot) and `language`. A successful response must return JSON `{ "accepted": true }` after actually accepting the inquiry. Error status codes or missing acknowledgment show an error and preserve the form's values. A request is aborted after 10 seconds. Cross-origin deployments must authorize only the actual site origin with CORS.

## Local mock API

Run `python3 local-server.py` in this folder, then visit `http://127.0.0.1:8765/`. The server binds only to loopback. It validates requests, limits request size and request frequency, checks origins, and neither stores nor forwards inquiries. To exercise the HTTP flow, temporarily set `mode: 'live'`, `endpoint: '/api/inquiries'`; the mock returns `{ "accepted": true, "demo": true }`, which the page labels as a demo. `/api/inquiries?fail=1` deliberately returns 503. Restore the delivered demo config afterwards. `/__mobile` displays the actual homepage in a 390px iframe for layout review.

## Checks completed

- All 12 HTML pages, local script/style/image references, and internal anchors checked.
- JavaScript syntax checked using JavaScriptCore.
- Safari direct-file entry: language switch, Arabic direction, language persistence to division and project pages, healthcare filter, gallery open and Escape close.
- Safari local HTTP preview: 390px Arabic layout and mobile menu; form required-field behavior; mock HTTP success and 503 failure with form values preserved.
- Mock API: valid request accepted as a demo; invalid email rejected (422); unapproved origin rejected (403); intentional failure (503).
- Final configuration restored to demo mode. No real inquiries sent; no publication performed.

## Remaining limits

Remote project photos and Google Fonts require a connection. Some source detail pages could not be fetched during research. Unconfirmed location, date, area and role fields remain visibly marked; no missing facts were inferred. Only one supplied image exists for four projects; those galleries explicitly note that additional photos need confirmation. Reduced-motion CSS disables animation and smooth scrolling; the OS reduced-motion preference was not toggled during the live browser review. This was a Safari desktop and 390px viewport review, not a physical mobile-device compatibility test.
