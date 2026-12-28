/* B3, chapter 9: two rounds of the ribosome. The words are the second to the sixth one of the insulin message, and the chain has three amino acids at the start.
   The still twin is figs/B3/b3-09-one-step-in-five-frames.py. */
chbFigure("one-step-in-five-frames", (function () {
  var W = 440, H = 384, S = 60, X = 214, Y = 306, L = 25.2;
  var WORDS = ["GCC", "CUG", "UGG", "AUG", "CGC"], NAMES = ["Ala", "Leu", "Trp", "Met", "Arg"], INK = ["#6B7280", "#1D4ED8", "#C2410C", "#0F6868", "#86198F"];
  var FILL = { A: "#14532D", C: "#2563EB", G: "#F5C451", U: "#E0705A" }, SIGN = { A: "#fff", C: "#fff", G: "#000", U: "#000" }, PAIR = { A: "U", U: "A", G: "C", C: "G" };
  var UP = [[-2.35, 0.98], [-2.75, 1.7], [-2.6, 2.9], [-1.75, 3.95], [0, 4.4], [1.75, 3.95], [2.6, 2.9], [2.75, 1.7], [2.35, 0.98], [0, 0.92]];
  var LOW = [[-2.35, 0.74], [-2.75, 0.1], [-2.2, -0.75], [0, -1.05], [2.2, -0.75], [2.75, 0.1], [2.35, 0.74], [0, 0.8]];
  function n(x) { return x.toFixed(1); }
  function mix(kind, hex, part) {
    return part ? kind + '="' + hex + '" ' + kind + '-opacity="' + part / 100 + '"' : kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"';
  }
  function text(x, y, s, more) { return '<text class="lab" x="' + n(x) + '" y="' + n(y) + '" text-anchor="middle" ' + (more || "") + ">" + s + "</text>"; }
  function at(p) { return [X + S * p[0], Y - S * p[1]]; }
  function half(points, ink) {
    var q = points.map(at), m = q.length, d = "M" + n(q[0][0]) + " " + n(q[0][1]);
    q.forEach(function (b, k) {
      var a = q[(k + m - 1) % m], g = q[(k + 1) % m], e = q[(k + 2) % m];
      d += "C" + [b[0] + (g[0] - a[0]) / 6, b[1] + (g[1] - a[1]) / 6, g[0] - (e[0] - b[0]) / 6, g[1] - (e[1] - b[1]) / 6, g[0], g[1]].map(n).join(" ");
    });
    return '<path d="' + d + 'Z" stroke-width="1.6" ' + mix("fill", ink, 13) + ' stroke="' + ink + '" stroke-opacity="0.55"/>';
  }
  function letter(x, y, a, pale) {
    return '<rect x="' + n(x - 11.5) + '" y="' + n(y - 12) + '" width="23" height="24" fill="' + FILL[a] + '" opacity="' + (pale ? 0.55 : 1) + '"/>' +
      '<text x="' + n(x) + '" y="' + n(y + 5) + '" text-anchor="middle" font-size="14" ' + (pale ? 'class="lab"' : 'fill="' + SIGN[a] + '"') + ">" + a + "</text>";
  }
  function trna(i, u, lean, lift) {                          // the transfer RNA of word i with its foot at u, in units
    var ink = INK[i], pts = [[u, 0.86], [u, 1.75], [u + 0.16 * lean, 2.05], [u + 0.75 * lean, 2.45]], end = [u + lean, 2.8], d, q, o;
    pts = pts.map(function (p) { return at([p[0], p[1] + lift]); });
    q = at([end[0], end[1] + lift]);
    d = "M" + pts.map(function (p) { return n(p[0]) + " " + n(p[1]); }).join("L");
    o = '<path d="' + d + '" fill="none" stroke="' + ink + '" stroke-width="17"/><path d="' + d + '" fill="none" stroke-width="12.5" stroke="#F3F4F6"/>';
    o += '<line x1="' + n(pts[3][0]) + '" y1="' + n(pts[3][1]) + '" x2="' + n(q[0]) + '" y2="' + n(q[1]) + '" stroke="' + ink + '" stroke-width="2.5"/>';
    o += '<line x1="' + n(pts[0][0] - 36) + '" x2="' + n(pts[0][0] + 36) + '" y1="' + n(pts[0][1]) + '" y2="' + n(pts[0][1]) + '" stroke="' + ink + '" stroke-width="3"/>';
    WORDS[i].split("").forEach(function (a, k) { o += letter(pts[0][0] + (k - 1) * L, pts[0][1] + 13, PAIR[a]); });
    return { svg: o, end: q };
  }
  function beads(end, names) {                               // the lowest bead is the last amino acid
    var o = "", x = end[0], y = end[1] - 13;
    names.forEach(function (p, k) {
      o += '<circle cx="' + n(x) + '" cy="' + n(y - 27 * k) + '" r="14" stroke-width="1.6" stroke="' + p[1] + '" ' + mix("fill", p[1], 25) + "/>" + text(x, y - 27 * k + 4.5, p[0], 'font-size="12"');
    });
    return o;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.floor((v.step - 1) / 5), k = (v.step - 1) % 5;
      return { chain: 3 + r + (k > 1 ? 1 : 0), gtp: 2 * r + (k > 0 ? 1 : 0) + (k > 2 ? 1 : 0), say: "s" + (k + 1) };
    },
    draw: function (v, m, t) {
      var r = Math.floor((v.step - 1) / 5), k = (v.step - 1) % 5, moved = r + (k > 2 ? 1 : 0), p = 1 + r, a = p + 1, q, i;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + half(LOW, "#B45309") + half(UP, "#7C3AED");
      function name(j) { return [NAMES[j], INK[j]]; }
      var old = [["Met", INK[0]], name(0), name(1), name(2), name(3)].slice(0, p + 2).reverse();   // up to word p
      WORDS.forEach(function (w, j) {
        var u = X + 3 * L * (j - 1 - moved);
        if (u < 30 || u > W - 30) return;
        w.split("").forEach(function (b, h) { out += letter(u + (h - 1) * L, Y, b, true); });
        out += '<line x1="' + n(u - 36) + '" x2="' + n(u + 36) + '" y1="' + (Y + 16) + '" y2="' + (Y + 16) + '" stroke="' + INK[j] + '" stroke-width="4"/>';
      });
      ["E", "P", "A"].forEach(function (s, j) { out += text(X + 3 * L * (j - 1), Y + 38, s); });
      if (k < 3) {
        q = trna(p, 0, 0.36, 0); out += q.svg;
        if (k < 2) out += beads(q.end, old);
        q = trna(a, 1.26 + (k === 0 ? 0.75 : 0), -0.36, k === 0 ? 0.5 : 0); out += q.svg;
        out += beads(q.end, k < 2 ? [name(a)] : [name(a)].concat(old));
        if (k === 1) out += '<rect x="' + n(X + 3 * L - 41) + '" y="' + (Y - 54) + '" width="82" height="80" rx="8" fill="none" stroke-width="2.5" ' + mix("stroke", "#BE123C") + "/>";
      } else {
        if (k === 3) out += trna(p, -1.26, -0.3, 0).svg;
        else out += '<g opacity="0.55">' + trna(p, -2.1, -0.3, 0.55).svg + "</g>";
        q = trna(a, 0, 0.36, 0);
        out += q.svg + beads(q.end, [name(a)].concat(old));
      }
      return out;
    },
  };
})());
