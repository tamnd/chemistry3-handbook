/* Q1, chapter 7: Gram and Schmidt in four steps, with two arrows and with two bells.
   The still picture is figs/Q1/q1-07-make-them-square.py. */
chbFigure("make-them-square", (function () {
  var W = 400, H = 200, ONE = "#1D4ED8", TWO = "#C2410C", SHADOW = "#BE123C", NEW = "#15803D", GREY = "#64748B";
  var S = Math.pow(2 * Math.sqrt(0.2 * 1.3) / 1.5, 1.5), UP = Math.sqrt(1 - S * S), R = 130, OX = 26, OY = 168;
  var F = { a: 0, b: 4.2, c: -0.2, d: 1.02, x0: 218, x1: 388, y0: 180, y1: 14 };
  function X(f, v) { return f.x0 + (f.x1 - f.x0) * (v - f.a) / (f.b - f.a); }
  function Y(f, v) { return f.y0 - (f.y0 - f.y1) * (v - f.c) / (f.d - f.c); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, hex) {
    return '<text class="' + c + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  function curve(f, g, from, to, hex, width, dash) {
    var d = [], k, x;
    for (k = 0; k <= 160; k++) { x = from + (to - from) * k / 160; d.push(X(f, x).toFixed(1) + "," + Y(f, g(x)).toFixed(1)); }
    return '<polyline fill="none" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + ' style="' + ink("stroke", hex) + '" points="' + d.join(" ") + '"/>';
  }
  function dot(f, x, y, hex, r) { return '<circle cx="' + X(f, x).toFixed(1) + '" cy="' + Y(f, y).toFixed(1) + '" r="' + (r || 4) + '" style="' + ink("fill", hex) + '"/>'; }
  function bell(g) { return function (r) { return Math.pow(2 * g / Math.PI, 0.75) * Math.exp(-g * r * r); }; }
  var A = bell(0.2), B = bell(1.3);
  function arrow(x, y, hex, width, dash) {
    var a = Math.atan2(-(y - OY), x - OX), p = "", i, b;
    for (i = -1; i <= 1; i += 2) { b = a + i * 0.4; p += (x - 10 * Math.cos(b)).toFixed(1) + "," + (y + 10 * Math.sin(b)).toFixed(1) + " "; }
    return '<line x1="' + OX + '" y1="' + OY + '" x2="' + x.toFixed(1) + '" y2="' + y.toFixed(1) + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="3 3"' : "") + ' style="' + ink("stroke", hex) + '"/>' +
      '<polygon style="' + ink("fill", hex) + '" points="' + x.toFixed(1) + "," + y.toFixed(1) + " " + p + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { overlap: v.k < 3 ? S : 0, long: v.k === 3 ? UP : 1, say: ["lean", "shadow", "away", "stretch"][v.k - 1] };
    },
    draw: function (v, m, t) {
      var out = [], tx = OX + R * S, ty = OY - R * UP, vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(arrow(OX + R, OY, ONE, 2.4));
      out.push(arrow(tx, ty, v.k < 3 ? TWO : GREY, v.k < 3 ? 2.4 : 1.2, v.k > 2));
      if (v.k === 2) {
        out.push(line("ref", tx, ty, tx, OY));
        out.push('<line x1="' + OX + '" y1="' + (OY + 6) + '" x2="' + t.f2(tx) + '" y2="' + (OY + 6) + '" stroke-width="4" style="' + ink("stroke", SHADOW) + '"/>');
        out.push(text("lab", (OX + tx) / 2, OY + 24, (vi ? "bóng " : "shadow ") + t.num(S, 3), "middle", SHADOW));
      }
      if (v.k === 3) out.push(line("ref", tx, ty, OX, ty));
      if (v.k > 2) out.push(arrow(OX, OY - R * m.long, NEW, 2.6));
      if (v.k === 4) out.push('<polyline fill="none" stroke-width="1.2" style="' + ink("stroke", GREY) + '" points="' + (OX + 12) + "," + OY + " " + (OX + 12) + "," + (OY - 12) + " " + OX + "," + (OY - 12) + '"/>');
      out.push(line("ref", 218, Y(F, 0), 388, Y(F, 0)) + line("ref", 218, 180, 218, 14));
      out.push(curve(F, A, 0, 4.2, ONE, 2));
      if (v.k < 3) out.push(curve(F, B, 0, 4.2, TWO, 2.2));
      if (v.k === 2) out.push(curve(F, function (r) { return S * A(r); }, 0, 4.2, SHADOW, 2, "5 4"));
      if (v.k > 2) out.push(curve(F, function (r) { return (B(r) - S * A(r)) / (v.k === 4 ? UP : 1); }, 0, 4.2, NEW, 2.4));
      out.push(text("lab", 388, 196, vi ? "khoảng cách" : "distance", "end"));
      out.push(text("lab", 388, 110, vi ? "hàm 1" : "function 1", "end", ONE));
      out.push(text("lab", 262, 28, v.k < 3 ? (vi ? "hàm 2" : "function 2") : (vi ? "hàm 2 mới" : "the new function 2"), "start", v.k < 3 ? TWO : NEW));
      return out.join("");
    },
  };
})());
