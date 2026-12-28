/* T3, chapter 10: two roads to one medicine, each with its own share of solvent that comes back. See figure.yaml. */
chbFigure("lca-milestone-turns", (function () {
  var W = 460, H = 300, L = 50, R = 430, T = 40, B = 230, MASS = "#465B73", GONE = "#8F5B00";
  var FEED_OLD = 515.0 / 206.3 / Math.pow(0.9, 6), FEED_NEW = 266.3 / 206.3 / Math.pow(0.9, 3);
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function older(b) { return 2 * FEED_OLD + 30 * (1 - b / 100) * 4.4 + 90 * 0.07; }
  function newer(b) { return 2 * FEED_NEW + 12 * (1 - b / 100) * 4.4 + 45 * 0.07; }
  function px(b) { return L + (R - L) * b / 100; }
  function py(k) { return B - (B - T) * k / 150; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = older(v.old), b = newer(v.recent);
      return { older: a, newer: b, say: Math.abs(a - b) < 0.3 ? "tie" : b < a ? "newer" : "older" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, ya = py(m.older), yb = py(m.newer), xa = px(v.old), xb = px(v.recent);
      out += '<path class="axis" d="M' + L + " " + T + "V" + B + "H" + R + '" style="fill:none"/>';
      for (i = 0; i <= 150; i += 50) out += text(L - 6, py(i) + 4, i, "end");
      for (i = 0; i <= 100; i += 20) out += text(px(i), B + 18, i, "middle");
      out += text(L - 30, 22, vi ? "kg CO₂e cho 1 kg sản phẩm" : "kg CO₂e for 1 kg of product", "start") + text(R, B + 38, vi ? "phần trăm dung môi thu hồi" : "percent of the solvent that comes back", "end");
      out += '<path d="M' + t.f2(px(0)) + " " + t.f2(py(older(0))) + "L" + t.f2(px(100)) + " " + t.f2(py(older(100))) + '" style="fill:none;stroke:' + ink(GONE) + ';stroke-width:2"/>';
      out += '<path d="M' + t.f2(px(0)) + " " + t.f2(py(newer(0))) + "L" + t.f2(px(100)) + " " + t.f2(py(newer(100))) + '" style="fill:none;stroke:' + ink(MASS) + ';stroke-width:2;stroke-dasharray:6 4"/>';
      out += '<path d="M' + L + " " + t.f2(ya) + "H" + R + "M" + L + " " + t.f2(yb) + "H" + R + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-opacity:.35;stroke-dasharray:1 4"/>';
      out += '<circle cx="' + t.f2(xa) + '" cy="' + t.f2(ya) + '" r="6" style="fill:' + ink(GONE) + '"/><rect x="' + t.f2(xb - 5.5) + '" y="' + t.f2(yb - 5.5) + '" width="11" height="11" style="fill:' + ink(MASS) + '"/>';
      out += text(300, 60, (vi ? "đường cũ " : "older road ") + m.older.toFixed(1), "start", GONE) + text(300, 80, (vi ? "đường 1992 " : "road of 1992 ") + m.newer.toFixed(1), "start", MASS);
      return decimals(out + text(L - 30, 292, vi ? "Số tròn của chúng tôi; chưa tính thêm nhiệt để thu hồi." : "Our round numbers; the extra heat for more solvent back is not counted.", "start"), t);
    }
  };
})());
