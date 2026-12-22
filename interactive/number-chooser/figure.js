/* F4, chapter 2: two numbers at the symbol O. The front one is the number of particles, the small one the number of atoms in each.
   The still twin is figs/F4/f4-02-front-or-foot.py. */
chbFigure("number-chooser", (function () {
  var W = 400, H = 222, R = 17, COUNT = "#B45309", MARK = "#0F6868", RED = "#C30503";
  var AT = [[95, 105, 20], [300, 100, -35], [195, 165, 70], [200, 80, 5]];
  var SHAPE = { 1: [[0, 0]], 2: [[-14, 0], [14, 0]], 3: [[-24, 8], [0, -8], [24, 8]] };
  var SUB = ["", "", "₂", "₃"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { pieces: v.front, atoms: v.front * v.foot, say: ["one", "two", "three"][v.foot - 1] };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<text class="lab" x="200" y="26" text-anchor="middle"><tspan ' + ink("fill", MARK) + ">" + (v.front > 1 ? v.front + "\u00a0" : "") + "</tspan>O<tspan " + ink("fill", COUNT) + ">" + SUB[v.foot] + "</tspan></text>";
      out += '<rect x="30" y="42" width="340" height="170" fill="none" stroke-width="1.4" ' + ink("stroke", "#475569") + "/>";
      for (var i = 0; i < v.front; i++) {
        var a = AT[i][2] * Math.PI / 180;
        SHAPE[v.foot].forEach(function (p) {
          var x = AT[i][0] + p[0] * Math.cos(a) - p[1] * Math.sin(a), y = AT[i][1] + p[0] * Math.sin(a) + p[1] * Math.cos(a);
          out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + R + '" fill="' + RED + '" stroke="#1E293B" stroke-width="1"/>' +
            '<text x="' + t.f2(x) + '" y="' + t.f2(y + 5) + '" text-anchor="middle" fill="#ffffff" font-size="13">O</text>';
        });
      }
      return out;
    },
  };
})());
