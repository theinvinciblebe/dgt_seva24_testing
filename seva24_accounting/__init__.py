
from . import models


def post_init_hook(env):
    moves = env['account.move'].search([
        ('seva24_entry_type', '=', 'manual'),
        '|', '|',
        ('origin_payment_id', '!=', False),
        ('move_type', 'in', ('in_refund', 'out_refund')),
        ('line_ids.sale_line_ids.order_id.is_booking', '=', True),
    ])
    for move in moves:
        entry_type = move._seva24_guess_entry_type()
        if entry_type != 'manual':
            move.seva24_entry_type = entry_type
