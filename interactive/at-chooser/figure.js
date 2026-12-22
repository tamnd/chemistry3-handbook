/* F4, chapter 12: sixteen lines for alanine. Eight are the L form and eight the D form. The hand comes from the way round of the
   groups as the eye at the first one sees them. */
chbFigure("at-chooser", (function () {
  var W = 510, H = 232;
  var LINE = ["C", "", "C(=O)O", "N"], FRONT = ["C", "", "OC(=O)", "N"], NAMES = ["CH3", "H", "COOH", "NH2"];

  function order(v) {
    var f = v.first - 1, rest = [0, 1, 2, 3].filter(function (g) { return g !== f && g !== 1; }), n = rest.length, q;
    if (v.order === 2) { q = rest[n - 1]; rest[n - 1] = rest[n - 2]; rest[n - 2] = q; }
    return (f === 1 ? [1] : [f, 1]).concat(rest);
  }
  function text(o, sign) {
    var c = "[C" + (sign === 2 ? "@@" : "@") + "H]";
    return o[0] === 1 ? c + "(" + LINE[o[1]] + ")(" + LINE[o[2]] + ")" + LINE[o[3]] : FRONT[o[0]] + c + "(" + LINE[o[2]] + ")" + LINE[o[3]];
  }
  function exchanges(o) {
    var a = o.slice(), n = 0, i, k;
    for (i = 0; i < 4; i++) if (a[i] !== i) { k = a.indexOf(i); a[k] = a[i]; a[i] = i; n++; }
    return n;
  }
  /* L-alanine: from CH3 the groups H, COOH, NH2 go with the clock. */
  function isL(v) { return (exchanges(order(v)) + (v.sign === 2 ? 0 : 1)) % 2 === 0; }
  function small(s) { return s.replace(/(\d)/g, '<tspan dy="2.5" font-size="8">$1</tspan><tspan dy="-2.5">\u200b</tspan>'); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { exchanges: exchanges(order(v)), signs: v.sign, say: isL(v) ? "l" : "d" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = order(v), s = v.sign === 2 ? 1 : -1, cx = 150, cy = 142, r = 42, l = isL(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      out += '<text style="font-size:19px;font-family:ui-monospace,Menlo,Consolas,monospace" fill="currentColor" x="255" y="30" text-anchor="middle">' + text(o, v.sign) + "</text>";
      function at(k, q) { var a = s * 2 * Math.PI * k / 3; return [cx + q * Math.sin(a), cy - q * Math.cos(a)]; }
      out += '<circle class="fill-soft" cx="' + cx + '" cy="' + cy + '" r="80"/>';
      for (k = 0; k < 3; k++) {
        var p = at(k, r), side = k ? (p[0] > cx ? 1 : -1) : 0, g = [p[0] + 14 * side, side ? p[1] + 4 : p[1] - 16];
        out += '<line class="stick" x1="' + cx + '" y1="' + cy + '" x2="' + t.f2(p[0]) + '" y2="' + t.f2(p[1]) + '"/><circle class="body" cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="10"/>';
        out += '<text class="num" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 3.5) + '" text-anchor="middle">' + (k + 2) + '</text><text class="lab" x="' + t.f2(g[0]) + '" y="' + t.f2(g[1]) + '" text-anchor="' + ["end", "middle", "start"][side + 1] + '">' + small(NAMES[o[k + 1]]) + "</text>";
      }
      for (k = 0; k < 2; k++) {
        var a = at(k + 0.24, 26), b = at(k + 0.72, 26), e = at(k + 0.86, 26), c = at(k + 0.72, 22), d = at(k + 0.72, 30);
        out += '<path class="force" style="fill:none" d="M' + t.f2(a[0]) + " " + t.f2(a[1]) + "A26 26 0 0 " + (s > 0 ? 1 : 0) + " " + t.f2(b[0]) + " " + t.f2(b[1]) + '"/><path class="fill-a" d="M' + t.f2(e[0]) + " " + t.f2(e[1]) + "L" + t.f2(c[0]) + " " + t.f2(c[1]) + "L" + t.f2(d[0]) + " " + t.f2(d[1]) + 'Z"/>';
      }
      out += '<circle class="body" cx="' + cx + '" cy="' + cy + '" r="11"/><text class="num" x="' + cx + '" y="' + (cy + 3.5) + '" text-anchor="middle">1</text>';
      out += '<text class="num" x="' + cx + '" y="52" text-anchor="middle">' + (vi ? "mắt ở phía nhóm 1: " : "the eye is at 1: ") + small(NAMES[o[0]]) + "</text>";
      /* the drawing: CH3 left, COOH right, NH2 below on a wedge (L) or on a broken wedge (D) */
      var x = 350, y = 132;
      out += '<path class="line" d="M' + (x - 39) + " " + (y - 22) + "L" + x + " " + y + "L" + (x + 39) + " " + (y - 22) + "L" + (x + 64) + " " + (y - 8) + "M" + (x + 36.5) + " " + (y - 22) + "V" + (y - 54) + "M" + (x + 41.5) + " " + (y - 22) + "V" + (y - 54) + '"/>';
      if (l) out += '<path fill="currentColor" d="M' + x + " " + y + "L" + (x - 5) + " " + (y + 32) + "L" + (x + 5) + " " + (y + 32) + 'Z"/>';
      else for (k = 1; k <= 7; k++) out += '<line stroke="currentColor" stroke-width="1.3" x1="' + t.f2(x - 0.6 - 0.63 * k) + '" y1="' + t.f2(y + 4.5 * k) + '" x2="' + t.f2(x + 0.6 + 0.63 * k) + '" y2="' + t.f2(y + 4.5 * k) + '"/>';
      out += '<text class="lab" x="' + (x + 39) + '" y="' + (y - 58) + '" text-anchor="middle">O</text><text class="lab" x="' + (x + 66) + '" y="' + (y) + '">OH</text><text class="lab" x="' + (x - 4) + '" y="' + (y + 45) + '">' + small("NH2") + "</text>";
      return out + '<text class="' + (l ? "lab a" : "lab") + '" x="' + (x + 8) + '" y="218" text-anchor="middle" font-weight="bold">' + (l ? "L-alanine" : "D-alanine") + "</text>";
    },
  };
})());
