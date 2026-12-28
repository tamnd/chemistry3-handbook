/* T3, chapter 7: one kilogram of glucose on its way to a product, step by step. See figure.yaml. */
chbFigure("cgr-where-the-mass-goes", (function () {
  var W = 460, H = 190, X = 20, L = 420, MASS = "#465B73", GONE = "#8F5B00", WATER = "#1F6FB8", C = 12.011, HY = 1.008, O = 15.999;
  function molar(c, h, o) { return c * C + h * HY + o * O; }
  var SUGAR = molar(6, 12, 6), GAS = molar(1, 0, 2), WET = molar(0, 2, 1);
  var WAYS = [["polylactide", "polylactide", 0, 2], ["HMF", "HMF", 0, 3], ["ethanol", "ethanol", 2, 0], ["ethene", "ethene", 2, 2]];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, anchor, hex) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y + '" text-anchor="' + anchor + '"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>"; }
  function way(v) { return WAYS[Math.max(1, Math.min(4, Math.round(v.which))) - 1]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = way(v), step = Math.round(v.step), gas = step > 0 ? 1000 * r[2] * GAS / SUGAR : 0, wet = step > 1 ? 1000 * r[3] * WET / SUGAR : 0;
      return { left: 1000 - gas - wet, gas: gas, water: wet, say: step === 0 ? "start" : step === 1 ? (r[2] ? "gas" : "nogas") : (r[3] ? "end" : "nowater") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = way(v), k, s = "", a = X + L * m.left / 1000, b = a + L * m.gas / 1000, y = 62, h = 46;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += text(X, 30, (vi ? "từ 1 kg glucose đến " : "from 1 kg of glucose to ") + r[vi ? 1 : 0], "start");
      out += '<rect x="' + X + '" y="' + y + '" width="' + t.f2(a - X) + '" height="' + h + '" style="fill:' + MASS + ';fill-opacity:.45;stroke:' + ink(MASS) + '"/>';
      if (m.gas > 0) {
        out += '<rect x="' + t.f2(a) + '" y="' + y + '" width="' + t.f2(b - a) + '" height="' + h + '" style="fill:' + GONE + ';fill-opacity:.25;stroke:' + ink(GONE) + '"/>';
        for (k = a + 4; k < b + h; k += 8) {
          var x1 = Math.min(k, b), y1 = y + Math.max(0, k - b), x2 = Math.max(a, k - h), y2 = y + Math.min(h, k - a);
          s += "M" + t.f2(x1) + " " + t.f2(y1) + "L" + t.f2(x2) + " " + t.f2(y2);
        }
        out += '<path d="' + s + '" style="fill:none;stroke:' + ink(GONE) + ';stroke-width:.8"/>';
        out += text((a + b) / 2, y + h + 20, "CO₂ " + t.num(m.gas, 0) + " g", "middle", GONE);
      }
      if (m.water > 0) {
        out += '<rect x="' + t.f2(b) + '" y="' + y + '" width="' + t.f2(X + L - b) + '" height="' + h + '" style="fill:' + WATER + ';fill-opacity:.4;stroke:' + ink(WATER) + '"/>';
        out += text((b + X + L) / 2, y + h + 20, (vi ? "nước " : "water ") + t.num(m.water, 0) + " g", "middle", WATER);
      }
      out += text((X + a) / 2, y + h + 20, t.num(m.left, 0) + " g", "middle", MASS);
      return out + text(X, 170, vi ? "thanh dài bằng 1 kg; các phần bên phải đã rời đi" : "the bar is 1 kg long; the parts on the right have left", "start");
    }
  };
})());
