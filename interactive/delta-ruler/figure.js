/* F3, chapter 12: the ruler of the hydrogen delta, with a zoom on the standard water. The values are in figure.yaml. */
chbFigure("delta-ruler", (function () {
  var W = 400, H = 200, LIGHT = "#4C7391", MEAN = "#5B3E8C", OTHER = "#8A5A00", HEAVY = "#B3471B";
  var X0 = 18, X1 = 382, Y = 158;
  var BANDS = [
    { lo: -904.5, hi: 818.6, y: 24, c: MEAN, name: "table" }, { lo: -813, hi: -56, y: 50, c: HEAVY, name: "cylinder" },
    { lo: -495, hi: 129, y: 76, c: LIGHT, name: "waters" }, { lo: -198.3, hi: 12.4, y: 102, c: LIGHT, name: "rivers" }];
  var NAMES = {
    en: { table: "interval of the table", cylinder: "hydrogen from cylinders", waters: "natural waters", rivers: "rivers of the United States",
      tap: "tap", standard: "standard", juice: "juice" },
    vi: { table: "khoảng trong bảng", cylinder: "hydrogen trong bình", waters: "nước tự nhiên", rivers: "sông ở Hoa Kỳ",
      tap: "nước máy", standard: "chuẩn", juice: "nước cam" } };
  var DOTS = [{ d: -16.8, u: 1.7, c: LIGHT, name: "tap" }, { d: 0, u: 0, c: "", name: "standard" }, { d: 16.2, u: 1.7, c: OTHER, name: "juice" }];

  function half(z) { return 1000 / Math.pow(2, z); }
  function ink(kind, hex) { return kind + ":" + (hex ? "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))" : "var(--ink, #1a1a1a)"); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function step(span) {
    var p = Math.pow(10, Math.floor(Math.log(span / 4) / Math.LN10)), k = span / 4 / p;
    return p * (k >= 5 ? 5 : k >= 2 ? 2 : 1);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var span = 2 * half(v.z);
      return { span: span, atoms: span * 0.15576, say: v.z === 0 ? "all" : v.z < 3 ? "waters" : v.z < 5 ? "near" : "glasses" };
    },
    draw: function (v, m, t) {
      var out = [], h = half(v.z), s = step(2 * h), k, words = NAMES[t.lang] || NAMES.en, seen = 2 * 16.2 / (2 * h) * (X1 - X0) > 60;
      function X(d) { return X0 + (X1 - X0) * (d + h) / (2 * h); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      BANDS.forEach(function (b) {
        var a = Math.max(X0 - 6, X(b.lo)), e = Math.min(X1 + 6, X(b.hi));
        if (e <= a) return;
        out.push('<rect x="' + t.f2(a) + '" y="' + b.y + '" width="' + t.f2(e - a) + '" height="7" style="' + ink("fill", b.c) + ';fill-opacity:0.45"/>');
        out.push(text("lab", Math.min(Math.max((a + e) / 2, 90), W - 90), b.y - 4, words[b.name]));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y + '" x2="' + X1 + '" y2="' + Y + '" style="' + ink("stroke", "") + ';stroke-width:1.2"/>');
      for (k = Math.ceil(-h / s - 1e-9); k * s <= h * (1 + 1e-9); k++) {
        out.push('<line x1="' + t.f2(X(k * s)) + '" y1="' + Y + '" x2="' + t.f2(X(k * s)) + '" y2="' + (Y + 5) + '" style="' + ink("stroke", "") + '"/>');
        out.push(text("num", X(k * s), Y + 18, t.num(k * s, 0)));
      }
      out.push(text("num", X1, Y + 34, "‰", "end"));
      DOTS.forEach(function (p) {
        var x = X(p.d);
        if (seen && p.u) {
          out.push('<line x1="' + t.f2(X(p.d - p.u)) + '" y1="' + Y + '" x2="' + t.f2(X(p.d + p.u)) + '" y2="' + Y + '" style="' + ink("stroke", p.c) + ';stroke-width:6;stroke-opacity:0.4"/>');
        }
        out.push('<circle cx="' + t.f2(x) + '" cy="' + Y + '" r="4" style="' + ink("fill", p.c) + '"/>');
        if (seen || p.name === "standard") out.push(text("lab", x, Y - 12, words[p.name]));
      });
      return out.join("");
    },
  };
})());
