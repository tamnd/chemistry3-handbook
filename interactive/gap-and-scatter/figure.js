/* F3, chapter 8: two groups of eight readings. One slider spreads them, the other moves them apart. The bar below is the uncertainty of the gap. */
chbFigure("gap-and-scatter", (function () {
  var W = 400, H = 176, MADE = "#B3471B", AIR = "#4C7391", GAP = "#5B3E8C", X0 = 18, X1 = 382, LOW = 70, HIGH = 130, Y0 = 146;
  var ONE = [-13, -9, -6, -2, 1, 5, 10, 14], TWO = [-18, -8, -4, -1, 3, 6, 9, 13];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function sum(a) { return a.reduce(function (p, q) { return p + q; }, 0); }
  function mean(a) { return sum(a) / a.length; }
  function square(a) { var m = mean(a); return sum(a.map(function (x) { return (x - m) * (x - m); })) / (a.length - 1); }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, more) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>';
  }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }
  function X(v) { return X0 + (X1 - X0) * (v - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.scatter / 10, u = k * Math.sqrt((square(ONE) + square(TWO)) / 8), t = v.gap / u;
      return { k: k, exact: u, u: round(u, 100), t: round(t, 10), say: v.gap === 0 ? "none" : t < 2 ? "chance" : t < 3 ? "doubt" : "real" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x, a = 100 - v.gap / 2, b = 100 + v.gap / 2;
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (x = LOW; x <= HIGH; x += 10) {
        out.push('<line class="tick" x1="' + t.f2(X(x)) + '" y1="' + Y0 + '" x2="' + t.f2(X(x)) + '" y2="' + (Y0 + 5) + '"/>', text("num", X(x), Y0 + 18, t.num(x, 0)));
      }
      ONE.forEach(function (e) { out.push(dot(X(a + e * m.k), 118, 4, MADE)); });
      TWO.forEach(function (e) { out.push(dot(X(b + e * m.k), 84, 4, AIR)); });
      out.push(line(X(a), 106, X(a), 130, MADE, 2.6), line(X(b), 72, X(b), 96, AIR, 2.6));
      out.push(line(X(a), 104, X(a), 46, GAP, 0.8, 'stroke-dasharray="3 3"'), line(X(b), 70, X(b), 46, GAP, 0.8, 'stroke-dasharray="3 3"'));
      out.push(line(X(a), 46, X(b), 46, GAP, 2.4), text("num", X(100), 40, "x\u0304\u2082 \u2212 x\u0304\u2081"));
      out.push(line(X(100 - m.exact / 2), 16, X(100 + m.exact / 2), 16, GAP, 7), text("num", X(100 + m.exact / 2) + 8, 20, "u", "start"));
      return out.join("");
    },
  };
})());
