/* P9, chapter 4: the shares of three ways out of S1 when the change of spin gets quicker. The widths are shares. See figure.yaml. */
chbFigure("slow-but-still-first", (function () {
  var W = 480, H = 320, ALL = 130, X0 = 14, X1 = 130, X2 = 300, GLOW = 2e8, LOSS = 1e7, HUE = ["#1D4ED8", "#6B7280", "#B45309"], IN = "#475569";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.pow(10, v.power), all = GLOW + LOSS + k, turned = 100 * k / all;
      return { glow: 100 * GLOW / all, loss: 100 * LOSS / all, turned: turned, life: 1e9 / all, say: turned < 1 ? "rare" : k < GLOW ? "behind" : turned < 90 ? "first" : "nearly" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", mid = H / 2 + 8, top = mid - ALL / 2, end = 34, gap = 48, names = vi ? ["ph\u00e1t s\u00e1ng", "nhi\u1ec7t", "t\u1edbi T\u2081"] : ["glow", "heat", "to T\u2081"];
      var share = [m.glow, m.loss, m.turned], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<rect x="' + X0 + '" y="' + t.f2(top) + '" width="' + (X1 - X0) + '" height="' + ALL + '" style="fill-opacity:0.25;stroke:none;' + ink("fill", IN) + '"/>';
      share.forEach(function (q, i) {
        var w = ALL * q / 100, c = (X1 + X2) / 2, y = end + w / 2, r = w / 2 + 6;
        out += '<path d="M' + X1 + " " + t.f2(top) + " C" + c + " " + t.f2(top) + " " + c + " " + t.f2(end) + " " + X2 + " " + t.f2(end) + " L" + X2 + " " + t.f2(end + w) + " C" + c + " " + t.f2(end + w) + " " + c + " " +
          t.f2(top + w) + " " + X1 + " " + t.f2(top + w) + ' Z" style="fill-opacity:0.45;stroke-width:1;' + ink("fill", HUE[i]) + ";" + ink("stroke", HUE[i]) + '"/>';
        out += '<polygon points="' + X2 + "," + t.f2(y - r) + " " + (X2 + 18) + "," + t.f2(y) + " " + X2 + "," + t.f2(y + r) + '" style="' + ink("fill", HUE[i]) + '"/>';
        out += word(X2 + 28, y + 5, names[i] + " " + t.num(q, 1) + " %", "start", HUE[i], true);
        top += w;
        end += w + gap;
      });
      return out + word((X0 + X1) / 2, mid + 5, vi ? "100 \u1edf S\u2081" : "100 in S\u2081", "middle");
    },
  };
})());
