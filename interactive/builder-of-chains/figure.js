/* O1, chapter 11: a longer chain from ethyne and two bromides, on paper; see figure.yaml. */
chbFigure("builder-of-chains", (function () {
  var W = 440, H = 262, STEP = 34, CY = 100;
  var STEM = [0, 0, "eth", "prop", "but", "pent", "hex", "hept", "oct", "non", "dec"];
  var BROMIDE = ["", "bromomethane", "bromoethane", "1-bromopropane", "1-bromobutane"];

  function name(v) {
    var n = 2 + v.left + v.right, at = Math.min(v.left, v.right) + 1, end = v.last ? "ene" : "yne";
    var s = STEM[n] + (n < 4 ? "" : "-" + at + "-") + end;
    return v.last && v.left && v.right ? (v.last === 1 ? "(Z)-" : "(E)-") + s : s;
  }
  // The corners of one arm. The turns are 0 and 60 degrees in an alkyne, where the first step goes straight on.
  function arm(x, y, n, first, second) {
    var out = [[x, y]], k, a;
    for (k = 0; k < n; k++) {
      a = (k % 2 ? second : first) * Math.PI / 180;
      x += STEP * Math.cos(a); y -= STEP * Math.sin(a);
      out.push([x, y]);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = 2 + v.left + v.right, both = v.left && v.right;
      return { carbon: n, hydrogen: 2 * n - 2 + (v.last ? 2 : 0),
        say: v.last ? (both ? (v.last === 1 ? "z" : "e") : "neither") : both ? "alkyne" : v.left || v.right ? "one" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var a = W / 2 - STEP / 2, b = W / 2 + STEP / 2, cy = CY + (v.last === 1 && v.left && v.right ? 26 : 0);
      function text(cls, x, y, s, colour) {
        return '<text class="' + cls + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>";
      }
      function chain(p, colour) {
        return p.length < 2 ? "" : '<path fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="2.6" stroke="' + colour + '" d="M' +
          p.map(function (q) { return t.f2(q[0]) + " " + t.f2(q[1]); }).join("L") + '"/>';
      }
      var right = v.last ? arm(b, cy, v.right, 60, 0) : arm(b, cy, v.right, 0, 60);
      var left = !v.last ? arm(a, cy, v.left, 180, 240) : v.last === 2 && v.right ? arm(a, cy, v.left, 240, 180) : arm(a, cy, v.left, 120, 180);
      out += chain(left, "#1D4ED8") + chain(right, "#B45309");
      (v.last ? [-2.6, 2.6] : [-5, 0, 5]).forEach(function (d) {
        out += '<line class="line" style="stroke-width:2.4" x1="' + t.f2(a) + '" x2="' + t.f2(b) + '" y1="' + t.f2(cy + d) + '" y2="' + t.f2(cy + d) + '"/>';
      });
      if (!v.last) {
        [[v.left, a, -1], [v.right, b, 1]].forEach(function (e) {
          if (!e[0]) { out += '<line class="line" style="stroke-width:2.4" x1="' + t.f2(e[1]) + '" x2="' + t.f2(e[1] + 24 * e[2]) + '" y1="' + cy + '" y2="' + cy + '"/>' + text("lab", e[1] + 33 * e[2], cy + 5, "H"); }
        });
      }
      out += text("lab", W / 2, 196, name(v));
      function side(n, x, colour, word) {
        return text("num", x, 222, word) + text("num", x, 238, n ? "NH₂⁻, " + (vi ? "rồi " : "then ") + BROMIDE[n] : vi ? "không có gì" : "nothing", colour);
      }
      out += side(v.left, 82, "#1D4ED8", vi ? "bên trái" : "on the left") + side(v.right, 358, "#B45309", vi ? "bên phải" : "on the right");
      return out + text("num", W / 2, 222, vi ? "bước cuối" : "last step") +
        text("num", W / 2, 238, [vi ? "không có gì" : "nothing", vi ? "kim loại, H₂" : "tired metal, H₂", vi ? "Na, NH₃ lỏng" : "Na, liquid NH₃"][v.last]);
    },
  };
})());
