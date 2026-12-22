/* F4, chapter 5: the hidden hydrogens of caffeine, carbon by carbon. The numbers are in figure.yaml. The still twin is
   figs/F4/f4-05-count-by-colour.py. */
chbFigure("count-the-hidden", (function () {
  var W = 400, H = 236, X0 = 20, Y0 = 20, MARK = "#0F6868", COUNT = "#B45309";
  // the places come from structures/caffeine.yaml: symbol, x, y; the bonds are pairs of atoms with their order
  var ATOMS = [["C", 160.6, 161.8], ["N", 150.1, 129.5], ["C", 170.1, 102], ["N", 150.1, 74.5], ["C", 117.8, 85], ["C", 117.8, 119],
    ["C", 88.3, 136], ["O", 88.3, 170], ["N", 58.9, 119], ["C", 29.4, 136], ["C", 58.9, 85], ["O", 29.4, 68], ["N", 88.3, 68], ["C", 88.3, 34],
    ["H", 128.3, 172.3], ["H", 171.1, 194.2], ["H", 193, 151.3], ["H", 204.1, 102], ["H", 12.4, 106.6], ["H", 0, 153], ["H", 46.4, 165.4],
    ["H", 122.3, 34], ["H", 88.3, 0], ["H", 54.3, 34]];
  var BONDS = [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 5, 2], [5, 1, 1], [5, 6, 1], [6, 7, 2], [6, 8, 1], [8, 9, 1], [8, 10, 1],
    [10, 11, 2], [10, 12, 1], [12, 4, 1], [12, 13, 1], [0, 14, 1], [0, 15, 1], [0, 16, 1], [2, 17, 1], [9, 18, 1], [9, 19, 1], [9, 20, 1],
    [13, 21, 1], [13, 22, 1], [13, 23, 1]];
  var MIDDLE = [141.2, 102];       // of the small ring: the second line of its double bonds is on this side
  var LETTER = { N: "#1D4ED8", O: "#B91C1C" };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(p, q, dx, dy, cut, more) {
    var x = q[1] - p[1], y = q[2] - p[2], u = cut / Math.sqrt(x * x + y * y);
    return '<line class="axis" stroke-width="1.4" ' + more + ' x1="' + (X0 + p[1] + dx + u * x).toFixed(1) + '" y1="' + (Y0 + p[2] + dy + u * y).toFixed(1) +
      '" x2="' + (X0 + q[1] + dx - u * x).toFixed(1) + '" y2="' + (Y0 + q[2] + dy - u * y).toFixed(1) + '"/>';
  }
  function bond(b, more) {
    var p = ATOMS[b[0]], q = ATOMS[b[1]], x = q[1] - p[1], y = q[2] - p[2], r = Math.sqrt(x * x + y * y), nx = -y / r, ny = x / r;
    if (b[2] === 1) return line(p, q, 0, 0, 0, more);
    if (q[0] === "O") return line(p, q, 2 * nx, 2 * ny, 0, more) + line(p, q, -2 * nx, -2 * ny, 0, more);
    var side = (MIDDLE[0] - p[1]) * nx + (MIDDLE[1] - p[2]) * ny > 0 ? 4 : -4;
    return line(p, q, 0, 0, 0, more) + line(p, q, side * nx, side * ny, 4, more);
  }
  function letter(a, more) {
    var x = (X0 + a[1]).toFixed(1), y = Y0 + a[2];
    return '<circle class="bg" cx="' + x + '" cy="' + y.toFixed(1) + '" r="7.5"/><text class="lab" text-anchor="middle" ' + (more || "") +
      (LETTER[a[0]] ? " " + ink("fill", LETTER[a[0]]) : "") + ' x="' + x + '" y="' + (y + 4.4).toFixed(1) + '">' + a[0] + "</text>";
  }

  var ORDER = [13, 9, 0, 2, 5, 4, 6, 10];                 // the carbons: the three ends, then the corners

  function lines(n) {                                     // the bonds from an atom to atoms that are not hydrogen
    return BONDS.reduce(function (s, b) {
      return s + ((b[0] === n || b[1] === n) && ATOMS[b[1]][0] !== "H" ? b[2] : 0);
    }, 0);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, i;
      for (i = 0; i < v.k; i++) sum += 4 - lines(ORDER[i]);
      var n = v.k ? lines(ORDER[v.k - 1]) : 0, h = v.k ? 4 - n : 0;
      return { carbons: v.k, sum: sum, lines: n, here: h,
        say: v.k === 0 ? "start" : v.k === ORDER.length ? "done" : n === 1 ? "end" : h === 0 ? "none" : "corner" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", now = v.k ? ORDER[v.k - 1] : -1;
      BONDS.forEach(function (b) {
        if (ATOMS[b[1]][0] !== "H") out.push(bond(b, ""));
        else if (b[0] === now) out.push(bond(b, 'stroke-dasharray="3 3"'));
      });
      ATOMS.forEach(function (a, i) {
        if (a[0] === "N" || a[0] === "O") out.push(letter(a, ""));
        else if (a[0] === "H" && BONDS.some(function (b) { return b[0] === now && b[1] === i; })) out.push(letter(a, ""));
      });
      ORDER.slice(0, v.k).forEach(function (n, i) {
        var a = ATOMS[n], x = (X0 + a[1]).toFixed(1), y = Y0 + a[2];
        out.push('<circle ' + ink("fill", n === now ? COUNT : MARK) + ' cx="' + x + '" cy="' + y.toFixed(1) + '" r="8.5"/>');
        out.push('<text class="num" text-anchor="middle" fill="#fff" style="fill:var(--paper, #fff)" x="' + x + '" y="' + (y + 3.6).toFixed(1) + '">' + (4 - lines(n)) + "</text>");
      });
      // the formula fills with the count
      var x = 260, rows = [["C", v.k, 8], ["H", m.sum, 10], ["N", 4, 4], ["O", 2, 2]];
      out.push('<text class="lab" x="' + x + '" y="46">' + (vi ? "đã đếm" : "counted so far") + "</text>");
      rows.forEach(function (r, i) {
        var y = 62 + 34 * i;
        out.push('<text class="lab" x="' + x + '" y="' + (y + 13) + '">' + r[0] + "</text>");
        out.push('<rect fill="none" stroke-width="1" ' + ink("stroke", "#64748B") + ' x="' + (x + 20) + '" y="' + y + '" width="80" height="18"/>');
        out.push('<rect fill-opacity="0.3" ' + ink("fill", r[0] === "H" ? COUNT : MARK) + ' x="' + (x + 20) + '" y="' + y + '" width="' + (80 * r[1] / r[2]).toFixed(1) + '" height="18"/>');
        out.push('<text class="lab" x="' + (x + 108) + '" y="' + (y + 13) + '">' + r[1] + "</text>");
      });
      return out.join("");
    },
  };
})());
