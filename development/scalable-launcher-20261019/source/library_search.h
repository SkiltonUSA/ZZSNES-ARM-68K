/* GPL-3.0-or-later. Store indices only. Display names and paths stay in the
 * library, including when its entry array moves during folder import. */
struct library_order {
    int *rows;
    unsigned count;
};

/* Rebuild after edits, including same-size changes such as a rename. */
static unsigned library_filter(struct library_order *order,
        const struct ui_model *m, const char *query, int *visible, int edited) {
    if (edited || order->count != m->count) {
        free(order->rows);
        order->rows = NULL;
        order->count = 0;
    }
    if (!m->count) return 0;
    if (!order->rows) {
        order->rows = malloc((size_t)m->count * sizeof(*order->rows));
        if (!order->rows) return ui_visible(m, 0, query, visible);
        order->count = ui_visible(m, 0, "", order->rows);
    }
    if (!query[0]) {
        memcpy(visible, order->rows, order->count * sizeof(*visible));
        return order->count;
    }
    unsigned count = 0;
    char title[UI_TITLE];
    for (unsigned i = 0; i < order->count; ++i) {
        int index = order->rows[i];
        const struct ui_entry *entry = &m->entry[index];
        ui_title(entry, title);
        if (ui_contains(title, query) || ui_contains(entry->path, query))
            visible[count++] = index;
    }
    return count;
}
