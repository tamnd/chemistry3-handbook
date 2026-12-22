/* F4, chapter 5: caffeine from all letters to the skeleton and back. The numbers are in figure.yaml. The still twin is
   figs/F4/f4-05-six-ways.py. */
chbFigure("every-corner-counts", (function () {
  var W = 400, H = 236, X0 = 96, Y0 = 20;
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

  // the step at which the letter of an atom goes: 1 for hydrogen, 2 for carbon, 3 for never
  function goes(a) { return a[0] === "H" ? 1 : a[0] === "C" ? 2 : 3; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var letters = ATOMS.filter(function (a) { return goes(a) > v.s; }).length, atoms = ATOMS.length;
      return { atoms: atoms, letters: letters, hidden: atoms - letters,
        say: v.s > 0 && v.g > 0 ? "ghost" : v.s === 0 ? "all" : v.s === 1 ? "carbons" : "bare" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pale = 'opacity="0.38"';
      BONDS.forEach(function (b) {
        var h = ATOMS[b[1]][0] === "H" && v.s > 0;
        if (!h || v.g > 0) out.push(bond(b, h ? pale : ""));
      });
      ATOMS.forEach(function (a) {
        var gone = goes(a) <= v.s;
        if (!gone || v.g > 0) out.push(letter(a, gone ? pale : ""));
      });
      return out.join("");
    },
  };
})());
