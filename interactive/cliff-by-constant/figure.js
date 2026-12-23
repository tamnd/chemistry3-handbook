/* A1, chapter 7: pM against the volume of EDTA for a constant and a concentration of your choice; see figure.yaml. */
chbFigure("cliff-by-constant", (function () {
  var W = 420, H = 260, X0 = 34, X1 = 290, Y0 = 212, Y1 = 26, LOW = 0, TOP = 14, V0 = 50, END = 12.5, BLUE = "#1D4ED8", ORANGE = "#B45309";
  // The free metal in mol/L for the whole metal cm and the whole EDTA cy, without a loss of digits.
  function free(cm, cy, k) {
    var b = 1 + k * (cy - cm), r = Math.sqrt(b * b + 4 * k * cm);
    return b > 0 ? 2 * cm / (b + r) : (r - b) / (2 * k);
  }
  // pM after v mL. The EDTA is four times as strong as the metal, so the end is at 12.50 mL each time.
  function pm(v, c, k) { return -Math.log(free(c * V0 / (V0 + v), 4 * c * v / (V0 + v), k)) / Math.LN10; }
  function X(v) { return X0 + (X1 - X0) * v / 25; }
  function Y(p) { return Y0 - (Y0 - Y1) * (p - LOW) / (TOP - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(c, x, y, u, w) { return '<line class="' + c + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + u.toFixed(2) + '" y2="' + w.toFixed(2) + '"/>'; }
  function text(c, x, y, s, side, hex) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.pow(10, v.power), k = Math.pow(10, v.lk), a = pm(12.4, c, k), b = pm(12.6, c, k), end = c * V0 / (V0 + END), open = 100 * free(end, end, k) / end;
      return { jump: b - a, conc: 1000 * c, open: open, low: a, high: b, say: open <= 0.1 ? "sharp" : open <= 1 ? "low" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = Math.pow(10, v.power), k = Math.pow(10, v.lk), pts = [], i, x, p, a = Y(m.low), b = Y(m.high);
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (p = 0; p <= TOP; p += 2) { if (p) out.push(line("grid", X0, Y(p), X1, Y(p))); out.push(text("num", X0 - 5, Y(p) + 3.5, p, "end")); }
      for (x = 0; x <= 25; x += 5) out.push(text("num", X(x), Y0 + 14, x));
      out.push(line("axis", X0, Y0, X1 + 4, Y0), line("axis", X0, Y0, X0, Y1 - 6), text("lab", X0 + 6, Y1 - 9, "pM", "start"));
      out.push(text("lab", X1, Y0 + 30, vi ? "thể tích EDTA, mL" : "volume of EDTA, mL", "end"));
      // A step that is small near the end: the cube of a number that goes evenly from one side to the other.
      for (i = -200; i <= 200; i++) { x = END + END * Math.pow(i / 200, 3); pts.push(X(x).toFixed(2) + "," + Y(pm(x, c, k)).toFixed(2)); }
      out.push(line("ref", X(END), Y0, X(END), Y1), '<polyline class="path" style="' + ink("stroke", BLUE) + '" points="' + pts.join(" ") + '"/>');
      out.push('<rect x="' + t.f2(X(END) - 5) + '" y="' + t.f2(b) + '" width="10" height="' + t.f2(Math.max(a - b, 1)) + '" fill-opacity="0.45" style="' + ink("fill", ORANGE) + '"/>');
      out.push(text("lab", 304, 60, vi ? "bước nhảy" : "jump", "start", ORANGE), text("lab", 304, 78, t.num(m.jump, 2), "start", ORANGE));
      out.push(text("lab", 304, 104, vi ? "từ 12,40" : "from 12.40", "start"), text("lab", 304, 122, vi ? "đến 12,60 mL" : "to 12.60 mL", "start"));
      return out.join("");
    },
  };
})());
