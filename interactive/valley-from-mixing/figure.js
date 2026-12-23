/* P3, chapter 12: a straight line and a slack rope add up to a valley, for A and B as ideal gases at 25 °C and 1 bar; see
   figure.yaml. The colours are those of the still picture. */
chbFigure("valley-from-mixing", (function () {
  var W = 420, H = 236, RT = 8.314462618 * 298.15 / 1000, GIBBS = "#0F6466";
  var X0 = 52, X1 = 330, Y0 = 206, Y1 = 22, LO = -7, HI = 7;
  function xln(x) { return x > 0 ? x * Math.log(x) : 0; }
  function mix(x) { return RT * (xln(x) + xln(1 - x)); }
  function X(x) { return X0 + (X1 - X0) * x; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v - LO) / (HI - LO); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function seg(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function curve(fn, t) {
    var p = [], i;
    for (i = 0; i <= 100; i++) p.push(t.f2(X(i / 100)) + "," + t.f2(Y(fn(i / 100))));
    return p.join(" ");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.exp(-v.g / RT), x = k / (1 + k);
      return { k: k, x: x, low: x * v.g + mix(x), percent: Math.round(x * 1000) / 10, say: v.g > 0 ? "up" : v.g < 0 ? "down" : "level" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [-6, -4, -2, 0, 2, 4, 6].forEach(function (y) {
        out.push(seg(y ? "grid" : "axis", X0, Y(y), X1, Y(y)), text("num", X0 - 6, Y(y) + 4, t.num(y, 0), "end"));
      });
      out.push(seg("axis", X0, Y0, X1, Y0), seg("axis", X0, Y0, X0, Y1 - 6));
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, t.num(x, x % 1 ? 1 : 0))); });
      out.push(text("lab", X1, Y0 + 28, vi ? "phần mol của B" : "share of B", "end"), text("lab", X0 - 34, 12, vi ? "G của hệ, kJ" : "G of the system, kJ", "start"));
      out.push('<polyline class="ref" fill="none" points="' + curve(mix, t) + '"/>', seg("path", X(0), Y(0), X(1), Y(v.g)));
      out.push('<polyline fill="none" stroke-width="2.2" ' + ink("stroke", GIBBS) + ' points="' + curve(function (x) { return x * v.g + mix(x); }, t) + '"/>');
      out.push('<circle class="dot-a" r="4" cx="' + t.f2(X(m.x)) + '" cy="' + t.f2(Y(m.low)) + '"/>');
      out.push(text("lab", X1 + 8, Y(v.g) + 4, "ΔG° = " + t.num(v.g, 1), "start"));
      return out.join("");
    },
  };
})());
