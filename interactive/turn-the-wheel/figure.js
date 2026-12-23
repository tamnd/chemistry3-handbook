/* O1, chapter 12: the wheel of chlorine and methane, moved step by step. Ten molecules of methane, ten of chlorine and one chlorine atom
   at the start. The still twin is figs/O1/o1-12-turn-the-wheel.py. */
chbFigure("turn-the-wheel", (function () {
  var W = 440, H = 230, N = 10, FIRST = 7, SECOND = -107, CL = "#3F7D20", ME = "#1D4ED8";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function count(steps) {
    var one = Math.ceil(steps / 2), two = Math.floor(steps / 2);      /* how often step 1 and step 2 have run */
    return { methane: N - one, hcl: one, chlorine: N - two, product: two, heat: FIRST * one + SECOND * two };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = count(v.steps);
      return { radicals: 1, made: k.product, heat: k.heat, say: v.steps === 0 ? "start" : v.steps === 2 * N ? "last" : v.steps % 2 ? "methyl" : "atom" };
    },
    draw: function (v, m, t) {
      var k = count(v.steps), cx = 110, cy = 112, r = 62, half = v.steps % 2, vi = t.lang === "vi";
      function text(x, y, s, extra) { return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (extra || "") + ">" + s + "</text>"; }
      function sub(s) { return s.replace(/(\d)/g, '<tspan font-size="75%" dy="3">$1</tspan><tspan dy="-3">\u200b</tspan>'); }
      function arc(a, b, on) {
        var p = [cx + r * Math.cos(a), cy + r * Math.sin(a)], q = [cx + r * Math.cos(b), cy + r * Math.sin(b)], u = [-Math.sin(b), Math.cos(b)];
        var w = [Math.cos(b), Math.sin(b)], line = on ? 'stroke-width="3.2"' : 'stroke-width="1.4" opacity="0.55"';
        return '<g fill="none" stroke="currentColor" stroke-linecap="round" ' + line + '><path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + "A" + r + " " + r + " 0 0 1 " + t.f2(q[0]) + " " +
          t.f2(q[1]) + "M" + t.f2(q[0] - 8 * u[0] + 5 * w[0]) + " " + t.f2(q[1] - 8 * u[1] + 5 * w[1]) + "L" + t.f2(q[0]) + " " + t.f2(q[1]) + "L" +
          t.f2(q[0] - 8 * u[0] - 5 * w[0]) + " " + t.f2(q[1] - 8 * u[1] - 5 * w[1]) + '"/></g>';
      }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += arc(-1.05, 1.05, v.steps > 0 && half) + arc(Math.PI - 1.05, Math.PI + 1.05, v.steps > 0 && !half);
      [["Cl\u2022", -r, CL, !half], ["CH3\u2022", r, ME, !!half]].forEach(function (b) {
        out += '<rect x="' + (cx - 25) + '" y="' + (cy + b[1] - 14) + '" width="50" height="28" rx="6" ' + (b[3] ? ink("fill", b[2]) : 'fill="none" ' + ink("stroke", b[2]) + ' stroke-dasharray="3 3"') + "/>";
        out += text(cx, cy + b[1] + 4.5, sub(b[0]), 'text-anchor="middle" ' + (b[3] ? 'style="fill:var(--paper, #fff);font-weight:700"' : ""));
      });
      out += text(cx, cy - 2, (vi ? "bước " : "step ") + v.steps, 'text-anchor="middle"') + text(cx, cy + 14, (vi ? "vòng " : "turn ") + Math.ceil(v.steps / 2), 'text-anchor="middle"');
      [["CH4", k.methane, "#43474D"], ["Cl2", k.chlorine, CL], ["HCl", k.hcl, "#9A3412"], ["CH3Cl", k.product, ME]].forEach(function (row, i) {
        var y = 52 + 36 * i;
        out += text(272, y + 5, sub(row[0]), 'text-anchor="end"');
        for (var n = 0; n < N; n++) out += '<rect x="' + (282 + 14 * n) + '" y="' + (y - 7) + '" width="11" height="14" rx="2" ' + (n < row[1] ? ink("fill", row[2]) : 'fill="none" stroke="currentColor" opacity="0.25"') + "/>";
      });
      out += text(272, 201, vi ? "gốc tự do" : "radicals", 'text-anchor="end"') + '<circle fill="currentColor" cx="288" cy="196" r="5"/>';
      return out;
    },
  };
})());
