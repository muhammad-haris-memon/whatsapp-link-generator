# WhatsApp Link Generator

Builds WhatsApp click-to-chat (`wa.me`) links from a phone number in international format, with an optional prefilled message that is URL-encoded for you. The number is validated first (digits only, 7-15 digits including country code, no leading 0), so broken links are caught before you share them.

A small, new open-source tool by Muhammad Haris. It uses only the Python
standard library, so there is nothing to install.

## How to run

```bash
python3 whatsapp_link_generator.py <number> [message...]
```

It can also be imported as a library: `from whatsapp_link_generator import build_link`.

## Example

```bash
python3 whatsapp_link_generator.py +1234567890 "Hello, I want to order"
```

## Tests

```bash
python3 -m unittest discover
```

## License

MIT — see [LICENSE](LICENSE).
