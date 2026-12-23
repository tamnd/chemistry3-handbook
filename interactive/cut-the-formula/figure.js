/* F5, chapter 1: a pair of scissors between two characters of a formula. The rule is the one of the text: a small letter stays with
   its capital, a digit stays with the digit before it, and everything else begins a piece. The still twin is
   figs/F5/f5-01-cut.py. */
chbFigure("cut-the-formula", (function () {
  var W = 440, H = 190, LIST = ["C12H22O11", "Ca(OH)2", "CuSO4·5H2O", "NaHCO3"];
  var HUES = { cap: "#1D4ED8", small: "#0F6868", digit: "#B45309", sign: "#6B7280" };

  function kind(r) { return /[A-Z]/.test(r) ? "cap" : /[a-z]/.test(r) ? "small" : /[0-9]/.test(r) ? "digit" : "sign"; }
  function together(a, b) { return kind(b) === "small" && kind(a) === "cap" ? "small" : kind(b) === "digit" && kind(a) === "digit" ? "digit" : ""; }
  function pieces(text) {
    var out = [];
    text.split("").forEach(function (r, i) { if (i && together(text[i - 1], r)) out[out.length - 1] += r; else out.push(r); });
    return out;
  }
  function box(x, y, w, h, r) {
    var c = HUES[kind(r)];
    return '<rect x="' + x.toFixed(1) + '" y="' + y + '" width="' + w + '" height="' + h + '" stroke="currentColor" stroke-width="1" fill="' + c +
      '" fill-opacity="0.18"/><text x="' + (x + w / 2).toFixed(1) + '" y="' + (y + h / 2 + 6) + '" font-size="17" font-family="monospace" text-anchor="middle" fill="currentColor">' + r + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var text = LIST[v.which - 1], place = Math.min(v.place, text.length - 1);
      return { begun: pieces(text.slice(0, place)).length, say: together(text[place - 1], text[place]) || "cut", place: place };
    },
    draw: function (v, m) {
      var text = LIST[v.which - 1], w = 38, x0 = (W - w * text.length) / 2, x = x0 + w * m.place, no = m.say !== "cut";
      var hue = no ? "#BE123C" : "#0F6868", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      text.split("").forEach(function (r, i) { out.push(box(x0 + w * i, 62, w, 36, r)); });
      out.push('<path d="M' + x.toFixed(1) + " 50V108" + '" stroke-width="2.4" fill="none" style="stroke:color-mix(in srgb, ' + hue + ' 76%, var(--ink, #1a1a1a))"' +
        (no ? ' stroke-dasharray="5 4"' : "") + "/>");
      [-1, 1].forEach(function (s) {
        out.push('<circle cx="' + (x + 7 * s).toFixed(1) + '" cy="20" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M' + (x + 4 * s).toFixed(1) + " 25L" +
          (x - 5 * s).toFixed(1) + ' 48" stroke="currentColor" stroke-width="2.4" fill="none"/>');
      });
      var p = pieces(text), gap = 12, all = p.reduce(function (s, q) { return s + 30 * q.length; }, 0) + gap * (p.length - 1), a = (W - all) / 2;
      p.forEach(function (q) {
        q.split("").forEach(function (r, i) { out.push(box(a + 30 * i, 136, 30, 30, r)); });
        a += 30 * q.length + gap;
      });
      return out.join("");
    },
  };
})());
