/* P9, chapter 14: a hundred excited states of photosystem II part between traps, valve and ordinary losses; see figure.yaml. */
chbFigure("valve-for-heat", (function () {
  var W = 480, H = 340, UNIT = 1.6, GAP = 46, X0 = 14, X1 = 150, X2 = 290, HUE = ["#15803D", "#334155", "#6B7280"], IN = "#475569";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = v.traps + v.valve + 1, a = [v.traps, v.valve, 1].sort(function (p, q) { return q - p; });
      var say = a[0] - a[1] < 1e-9 ? "shared" : v.traps === a[0] ? "work" : v.valve === a[0] ? "valve" : "plain";
      return { work: 100 * v.traps / all, shed: 100 * v.valve / all, other: 100 / all, life: 100 / all, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", share = [m.work, m.shed, m.other], whole = 100 * UNIT, mid = H / 2 + 6, top = mid - whole / 2, end = top - GAP, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var names = vi ? ["đẩy được electron", "nhiệt, qua van", "nhiệt và ánh sáng"] : ["move an electron", "heat, by the valve", "other heat, glow"];
      out += '<rect x="' + X0 + '" y="' + t.f2(top) + '" width="' + (X1 - X0) + '" height="' + t.f2(whole) + '" style="fill-opacity:0.25;stroke:none;' + ink("fill", IN) + '"/>';
      out += word((X0 + X1) / 2, mid - 6, vi ? "100 trạng thái" : "100 excited", "middle", null, true) + word((X0 + X1) / 2, mid + 14, vi ? "kích thích" : "states", "middle", null, true);
      share.forEach(function (q, i) {
        var w = UNIT * q, c = (X1 + X2) / 2, y = end + w / 2, r = w / 2 + 6;
        if (w > 0) {
          out += '<path d="M' + X1 + " " + t.f2(top) + " C" + c + " " + t.f2(top) + " " + c + " " + t.f2(end) + " " + X2 + " " + t.f2(end) + " L" + X2 + " " + t.f2(end + w) + " C" + c + " " + t.f2(end + w) + " " + c + " " +
            t.f2(top + w) + " " + X1 + " " + t.f2(top + w) + ' Z" style="fill-opacity:0.45;stroke-width:1;' + ink("fill", HUE[i]) + ";" + ink("stroke", HUE[i]) + '"/>';
          out += '<polygon points="' + X2 + "," + t.f2(y - r) + " " + (X2 + 18) + "," + t.f2(y) + " " + X2 + "," + t.f2(y + r) + '" style="' + ink("fill", HUE[i]) + '"/>';
        }
        out += word(X2 + 26, y - 3, t.num(q, 1) + " %", "start", HUE[i], true) + word(X2 + 26, y + 15, names[i], "start", HUE[i]);
        top += w;
        end += w + GAP;
      });
      return out;
    },
  };
})());
