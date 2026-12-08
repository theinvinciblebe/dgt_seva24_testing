# Seva24 for Odoo 19

This directory contains three Odoo addons that support Seva24's service-booking
workflow, operational reporting, and accounting views.

## Addons

| Addon | Purpose | Depends on |
| --- | --- | --- |
| `seva24_booking` | Booking lifecycle and operations: a nine-step status bar, vendor and technician assignment, job cards, rescheduling and cancellation, quotation PDF, product and category details in English and Khmer, and booking access roles. | Odoo `sale`, `account`, and `mail` |
| `seva24_dashboard` | Management dashboard with booking GMV, commission, vendor and staff performance, and popular services. | `seva24_booking` |
| `seva24_accounting` | Seva24 accounting menus and journal-entry views, including booking-aware entry descriptions. | `seva24_booking` |

The dashboard and accounting addons are optional. Install `seva24_booking` first;
the other two depend on it.

## Requirements

- Odoo 19
- The standard Odoo addons listed in the `seva24_booking` manifest
- This directory included in the Odoo addons path

## Install

From the Odoo server environment, add this directory to the configured addons
path, then install the addons you need. For all three addons:

```bash
python odoo-bin -c odoo.conf -d YOUR_DB \
  --addons-path="addons,odoo/addons,custom/dgt_seva24" \
  -i seva24_booking,seva24_dashboard,seva24_accounting \
  --stop-after-init
```

Adjust the addons path to match your Odoo checkout and configuration. To install
only the booking workflow, use `-i seva24_booking`. To apply code or data changes
to already-installed addons, use `-u` with the addon names instead of `-i`:

```bash
python odoo-bin -c odoo.conf -d YOUR_DB \
  --addons-path="addons,odoo/addons,custom/dgt_seva24" \
  -u seva24_booking,seva24_dashboard,seva24_accounting \
  --stop-after-init
```

Restart the Odoo service after upgrading if it is normally kept running.

## Development

The booking workflow has tests under `seva24_booking/tests/`; the dashboard has
tests under `seva24_dashboard/tests/`. Run module tests using the test options
supported by your Odoo setup, for example:

```bash
python odoo-bin -c odoo.conf -d YOUR_TEST_DB \
  --addons-path="addons,odoo/addons,custom/dgt_seva24" \
  -u seva24_booking,seva24_dashboard --test-enable \
  --stop-after-init
```

Use a disposable test database for test runs. The accounting addon currently has
no test directory.
