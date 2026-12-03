"""Workflow 07 - PO <-> shipment <-> invoice three-way match + dispute kit."""

def three_way_match(pos, shipments, invoices, price_tol=0.01, qty_tol=0):
    """Each row: {po, sku, qty, price}. Shipments: {po, sku, qty}. Invoices: {po, sku, qty, price, invoice}.
    Returns mismatch rows with the dollar impact."""
    key = lambda r: (str(r["po"]), str(r["sku"]))
    po = {key(r): r for r in pos}
    shp = {}
    for r in shipments:
        shp[key(r)] = shp.get(key(r), 0) + float(r["qty"])
    issues = []
    for inv in invoices:
        k = key(inv)
        q, p = float(inv["qty"]), float(inv["price"])
        if k not in po:
            issues.append({**inv, "issue": "no matching PO", "impact": round(q * p, 2)})
            continue
        ordered, shipped = float(po[k]["qty"]), shp.get(k, 0.0)
        if p - float(po[k]["price"]) > price_tol:
            issues.append({**inv, "issue": f"price above PO (${po[k]['price']})",
                           "impact": round((p - float(po[k]["price"])) * q, 2)})
        if q - shipped > qty_tol:
            issues.append({**inv, "issue": f"billed {q:g} but only {shipped:g} shipped",
                           "impact": round((q - shipped) * p, 2)})
        if q - ordered > qty_tol:
            issues.append({**inv, "issue": f"billed {q:g} but only {ordered:g} ordered",
                           "impact": round((q - ordered) * p, 2)})
    return issues

def dispute_letter(vendor, issues):
    total = sum(i["impact"] for i in issues)
    lines = [f"- Invoice {i.get('invoice','?')}, PO {i['po']}, SKU {i['sku']}: {i['issue']} (${i['impact']:,.2f})"
             for i in issues]
    return (f"Hello {vendor} billing team,\n\nWe reviewed recent invoices against our purchase orders "
            f"and receiving records and found the following discrepancies:\n" + "\n".join(lines) +
            f"\n\nTotal in question: ${total:,.2f}. Please send a corrected invoice or credit memo. "
            "Receiving records are available on request.\n\nThank you,")
