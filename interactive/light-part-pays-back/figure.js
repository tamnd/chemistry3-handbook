/* M3, chapter 14: energy of making and of petrol against the distance, for 10 kg of steel or 5.9 kg of aluminium in a car. */
chbFigure("light-part-pays-back", (function () {
  var W = 440, H = 290, L = 54, R = 420, TOP = 34, FOOT = 240, FAR = 250, HIGH = 4500, STEEL = "#475569", BLUE = "#1D4ED8",
    HEAVY = 10, LIGHT = 5.9, BILL = 292, NEW = 134.6, OLD = 5.5, PETROL = 34.2;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function px(d) { return L + (R - L) * d / FAR; }
  function py(e) { return FOOT - (FOOT - TOP) * e / HIGH; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bill = LIGHT * (NEW * (1 - v.scrap) + OLD * v.scrap), save = (HEAVY - LIGHT) / 100 * v.litres * PETROL, km = Math.max(0, (bill - BILL) / save * 100);
      return { bill: bill, save: save, km: km, say: km <= 0 ? "now" : km < 1e5 ? "soon" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y, each = v.litres * PETROL / 100 * 10;
      function line(start, mass, hex) {
        return '<line x1="' + L + '" y1="' + t.f2(py(start)) + '" x2="' + R + '" y2="' + t.f2(py(start + mass * each * FAR)) + '" style="' + ink("stroke", hex) + ';stroke-width:3"/>';
      }
      for (k = 0; k <= 5; k++) {
        x = t.f2(px(50 * k));
        out.push('<line class="grid" x1="' + x + '" y1="' + TOP + '" x2="' + x + '" y2="' + FOOT + '"/><text class="num" x="' + x + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + 50 * k + "</text>");
      }
      for (k = 0; k <= 4; k++) {
        y = py(1000 * k);
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(y) + '" x2="' + R + '" y2="' + t.f2(y) + '"/><text class="num" x="' + (L - 6) + '" y="' + t.f2(y + 4) + '" text-anchor="end">' + 1000 * k + "</text>");
      }
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "năng lượng làm ra và xăng, MJ" : "energy of making and of petrol, MJ") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "quãng đường, nghìn km" : "distance, thousand km") + "</text>");
      out.push(line(BILL, HEAVY, STEEL) + line(m.bill, LIGHT, BLUE));
      if (m.km > 0) {
        x = t.f2(px(m.km / 1000));
        y = t.f2(py(BILL + HEAVY * each * m.km / 1000));
        out.push('<line class="ref" x1="' + x + '" y1="' + y + '" x2="' + x + '" y2="' + FOOT + '"/><circle class="dot-a" r="5.5" cx="' + x + '" cy="' + y + '"/>');
      }
      out.push('<text class="lab" x="64" y="52" text-anchor="start" style="' + ink("fill", STEEL) + '">' + (vi ? "xám: thép, 10 kg" : "grey: steel, 10 kg") + "</text>");
      out.push('<text class="lab" x="64" y="70" text-anchor="start" style="' + ink("fill", BLUE) + '">' + (vi ? "xanh: nhôm, 5.9 kg".replace(".", ",") : "blue: aluminium, 5.9 kg") + "</text>");
      return out.join("");
    },
  };
})());
