/** @odoo-module **/

import { onWillStart, useState } from '@odoo/owl';
import { patch } from '@web/core/utils/patch';
import { ListController } from '@web/views/list/list_controller';

patch(ListController.prototype, {
    setup() {
        super.setup(...arguments);
        if (this.props.context.seva24_vendor_payout_list) {
            this.seva24PayoutSummary = useState({});
            onWillStart(async () => {
                Object.assign(this.seva24PayoutSummary, await this.orm.call(
                    'res.partner', 'get_seva24_payout_summary', [],
                ));
            });
        }
    },

    formatSeva24PayoutAmount(amount) {
        const summary = this.seva24PayoutSummary || {};
        const formatted = new Intl.NumberFormat(undefined, {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
        }).format(amount || 0);
        return summary.currency_position === 'before'
            ? `${summary.currency_symbol || '$'}${formatted}`
            : `${formatted} ${summary.currency_symbol || '$'}`;
    },
});
