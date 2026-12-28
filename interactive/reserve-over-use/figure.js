/* T4, chapter 8: rock sorted by its cost, a model. What lies to the left of the price is the reserve. See figure.yaml. */
chbFigure("reserve-over-use", (function () {
  var W = 440, H = 280, L = 48, R = 330, TOP = 34, FOOT = 222, HIGH = 420, HALF = 145.1, USE = 0.24, OCHRE = "#B45309", GREY = "#64748B";

  function pays(p, found) { return (300 + found) * p * p * p / (p * p * p + HALF * HALF * HALF); }
  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function px(p) { return L + (R - L) * p / 250; }
  function py(u) { return FOOT - (FOOT - TOP) * u / HIGH; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = pays(v.price, v.found);
      return { reserve: r, years: r / USE, rest: 300 + v.found - r, say: v.found > 0 ? "found" : v.price < 100 ? "low" : v.price > 100 ? "high" : "today" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, line = "", area = "", x = px(v.price), y, all = 300 + v.found, high;
      for (k = 0; k <= 400; k += 100) {
        y = t.f2(py(k));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/><text class="num" x="' + (L - 6) + '" y="' + t.f2(py(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      for (k = 0; k <= 250; k += 50) out.push('<text class="num" x="' + t.f2(px(k)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + k + "</text>");
      for (k = 0; k <= 250; k += 5) {
        line += (k ? "L" : "M") + t.f2(px(k)) + " " + t.f2(py(pays(k, v.found)));
        if (k <= v.price) area += (k ? "L" : "M") + t.f2(px(k)) + " " + t.f2(py(pays(k, v.found)));
      }
      out.push('<path d="' + area + "V" + FOOT + "H" + L + 'Z" style="' + ink("fill", OCHRE, 30) + '"/>');
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "quặng có lãi, tỉ tấn" : "rock that pays, billion tonnes") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "giá, đô la mỗi tấn" : "price, dollars a tonne") + "</text>");
      out.push('<line class="ref" x1="' + L + '" y1="' + t.f2(py(all)) + '" x2="' + R + '" y2="' + t.f2(py(all)) + '"/>');
      out.push('<text class="num" x="' + (L + 6) + '" y="' + t.f2(py(all) + 14) + '">' + (vi ? "tất cả đã biết: " : "all that is known: ") + all + "</text>");
      if (v.found > 0 || v.price !== 100) {
        out.push('<path fill="none" d="' + [0, 25, 50, 75, 100, 125, 150, 175, 200, 225, 250].map(function (p, i) { return (i ? "L" : "M") + t.f2(px(p)) + " " + t.f2(py(pays(p, 0))); }).join("") + '" style="' + ink("stroke", GREY) + ';stroke-width:1"/>');
      }
      out.push('<path fill="none" d="' + line + '" style="' + ink("stroke", OCHRE) + ';stroke-width:2.4"/>');
      out.push('<line class="ref" x1="' + t.f2(x) + '" y1="' + t.f2(py(m.reserve)) + '" x2="' + t.f2(x) + '" y2="' + FOOT + '"/>');
      out.push('<circle class="dot-a" r="5" cx="' + t.f2(x) + '" cy="' + t.f2(py(m.reserve)) + '"/>');
      /* The column at the right: all known rock, the part that pays in colour. */
      high = (FOOT - TOP) / HIGH;
      out.push('<rect x="362" y="' + t.f2(FOOT - high * all) + '" width="40" height="' + t.f2(high * all) + '" style="' + ink("fill", GREY, 25) + '"/>');
      out.push('<rect x="362" y="' + t.f2(FOOT - high * m.reserve) + '" width="40" height="' + t.f2(high * m.reserve) + '" style="' + ink("fill", OCHRE, 60) + '"/>');
      out.push('<text class="lab" x="382" y="' + (FOOT + 16) + '" text-anchor="middle">' + m.years.toFixed(0) + (vi ? " năm" : " years") + "</text>");
      out.push('<text class="num" x="382" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "ở mức dùng 2024" : "at the use of 2024") + "</text>");
      return out.join("");
    },
  };
})());
