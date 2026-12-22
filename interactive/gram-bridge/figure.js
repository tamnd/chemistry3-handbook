/* P1, chapter 2: a heap of atoms grows from one atom to one mole, on a ruler of masses where each tick to the right is a
   thousand times more. The numbers are in figure.yaml. The still twin is figs/P1/p1-02-gram-bridge.py. */
chbFigure("gram-bridge", (function () {
  var W = 400, H = 194, MARK = "#0F6868", NA = 6.02214076e23, U = 1.66053906892e-24;   // the number in a mole; g
  var ATOMS = [["H", 1.008], ["C", 12.011], ["O", 15.999], ["Na", 22.990], ["Fe", 55.845], ["Cu", 63.546]];
  var X0 = 22, X1 = 380, LO = -24.5, HI = 3, Y = 150;

  function lg(x) { return Math.log(x) / Math.LN10; }
  function X(e) { return X0 + (X1 - X0) * (e - LO) / (HI - LO); }              // e is the power of ten of the mass in g
  function count(s) { return s === 8 ? NA : Math.pow(10, 3 * s); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function up(s) { return '<tspan dy="-4" font-size="8">' + s + '</tspan><tspan dy="4"> </tspan>'; }
  function power(e) { return "10" + up(String(e).replace("-", "\u2212")); }
  function sci(x, t) {
    var e = Math.floor(lg(x) + 1e-12);
    return t.num(x / Math.pow(10, e), 3) + " \u00d7 " + power(e);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = ATOMS[v.atom - 1][1], g = one * U * count(v.s);
      return { one: one, full: one * U * NA, say: v.s === 0 ? "one" : v.s === 8 ? "mole" : g < 1e-4 ? "low" : "feel" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", a = ATOMS[v.atom - 1], g = a[1] * U * count(v.s), e, k, x, z;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');

      // what a balance can feel
      out.push('<rect class="fill-grid" fill-opacity="0.5" x="' + X(-4).toFixed(1) + '" y="70" width="' + (X(HI) - X(-4)).toFixed(1) + '" height="' + (Y - 70) + '"/>');
      out.push(text("lab", (X(-4) + X(HI)) / 2, 64, vi ? "cân đo được" : "a balance feels it"));

      // the heap in words
      out.push(text("lab", X0, 18, (vi ? "Số nguyên tử " : "Number of ") + a[0] + (vi ? ": " : " atoms: ") + (v.s === 0 ? "1" : v.s === 8 ? "6" + (vi ? "," : ".") + "022 \u00d7 " + power(23) : power(3 * v.s)), "start"));
      out.push(text("lab", X0, 36, (vi ? "Khối lượng: " : "Mass: ") + (g >= 0.1 ? t.num(g, 3) : sci(g, t)) + " g", "start"));

      // the ruler
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y + '" x2="' + (X1 + 6) + '" y2="' + Y + '"/>');
      for (e = -24; e <= 3; e += 3) {
        out.push('<line class="tick" x1="' + X(e).toFixed(1) + '" y1="' + Y + '" x2="' + X(e).toFixed(1) + '" y2="' + (Y + 4) + '"/>');
        out.push(text("num", X(e), Y + 17, e === 0 ? "1" : power(e)));
      }
      out.push(text("lab", X1 + 6, Y + 36, vi ? "khối lượng (g), mỗi vạch gấp 1000 lần" : "mass (g), a thousand times more at each mark", "end"));

      // the steps
      z = lg(a[1] * U);
      for (k = 0; k < v.s; k++) {
        x = [X(z + lg(count(k))), X(z + lg(count(k + 1)))];
        out.push('<path fill="none" stroke-width="1.8" ' + ink("stroke", MARK) + ' d="M' + x[0].toFixed(1) + "," + (Y - 4) + " Q" + ((x[0] + x[1]) / 2).toFixed(1) + "," + (Y - 54) + " " + x[1].toFixed(1) + "," + (Y - 4) + '"/>');
        if (k === v.s - 1) out.push(text("lab", (x[0] + x[1]) / 2, Y - 36, "\u00d7 " + (k === 7 ? t.num(602.2, 1) : "1000")));
      }
      out.push('<circle r="3" ' + ink("fill", MARK) + ' cx="' + X(z).toFixed(1) + '" cy="' + Y + '"/>');
      out.push('<circle class="dot-a" r="5" cx="' + X(lg(g)).toFixed(1) + '" cy="' + Y + '"/>');
      return out.join("");
    },
  };
})());
