/* P9, chapter 2: rate constants as the widths of three streams that leave S1; see figure.yaml. */
chbFigure("streams-with-widths", (function () {
  var W = 480, H = 340, UNIT = 7, GAP = 40, X0 = 14, X1 = 150, X2 = 318, HUE = ["#1D4ED8", "#6B7280", "#B45309"], IN = "#475569";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = v.light + v.heat + v.spin, a = [v.light, v.heat, v.spin].sort(function (p, q) { return q - p; });
      var say = a[0] - a[1] < 1e-9 ? "shared" : v.light === a[0] ? "bright" : v.heat === a[0] ? "warm" : "flipped";
      return { glow: 100 * v.light / all, loss: 100 * v.heat / all, turned: 100 * v.spin / all, life: 10 / all, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k = [v.light, v.heat, v.spin], whole = UNIT * (k[0] + k[1] + k[2]), mid = H / 2, top = mid - whole / 2, end = mid - whole / 2 - GAP;
      var share = [m.glow, m.loss, m.turned], names = vi ? ["\u00e1nh s\u00e1ng", "nhi\u1ec7t", "spin kh\u00e1c"] : ["light", "heat", "other spin"], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<rect x="' + X0 + '" y="' + t.f2(top) + '" width="' + (X1 - X0) + '" height="' + t.f2(whole) + '" style="fill-opacity:0.25;stroke:none;' + ink("fill", IN) + '"/>';
      k.forEach(function (q, i) {
        var w = UNIT * q, c = (X1 + X2) / 2, y = end + w / 2, r = w / 2 + 6;
        out += '<path d="M' + X1 + " " + t.f2(top) + " C" + c + " " + t.f2(top) + " " + c + " " + t.f2(end) + " " + X2 + " " + t.f2(end) + " L" + X2 + " " + t.f2(end + w) + " C" + c + " " + t.f2(end + w) + " " + c + " " +
          t.f2(top + w) + " " + X1 + " " + t.f2(top + w) + ' Z" style="fill-opacity:0.45;stroke-width:1;' + ink("fill", HUE[i]) + ";" + ink("stroke", HUE[i]) + '"/>';
        out += '<polygon points="' + X2 + "," + t.f2(y - r) + " " + (X2 + 18) + "," + t.f2(y) + " " + X2 + "," + t.f2(y + r) + '" style="' + ink("fill", HUE[i]) + '"/>';
        out += word(X2 + 26, y + 5, names[i] + " " + t.num(share[i], 0) + " %", "start", HUE[i], true);
        top += w;
        end += w + GAP;
      });
      return out + word((X0 + X1) / 2, Math.max(18, mid - whole / 2 - 10), vi ? "t\u1ea5t c\u1ea3 r\u1eddi S\u2081" : "all that leaves S\u2081", "middle");
    },
  };
})());
