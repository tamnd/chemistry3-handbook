/* O1, chapter 13: three alcohols and five helpers. The table is that of the still picture figs/O1/o1-13-exit-chooser.py. */
chbFigure("exit-chooser", (function () {
  var W = 420, H = 200, OXYGEN = "#C30503";
  var HELPERS = ["Br⁻", "HBr", "TsCl", "PBr₃", "SOCl₂"];
  // For each alcohol and helper: the group in the product, how it stands (up, back, both, plain), whether C−O breaks, and the name.
  var OUT = [
    [null, ["Br", "plain", 1, "1-bromobutane"], ["OTs", "plain", 0, "butyl tosylate"], ["Br", "plain", 1, "1-bromobutane"], ["Cl", "plain", 1, "1-chlorobutane"]],
    [null, ["Br", "both", 1, "2-bromobutane"], ["OTs", "up", 0, "butan-2-yl tosylate"], ["Br", "back", 1, "2-bromobutane"], ["Cl", "back", 1, "2-chlorobutane"]],
    [null, ["Br", "plain", 1, "2-bromo-2-methylpropane"], null, null, null]];
  var NAMES = ["butan-1-ol", "butan-2-ol", "2-methylpropan-2-ol"];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var hit = OUT[v.alcohol - 1][v.helper - 1];
      return { breaks: hit ? hit[2] : 0, say: "a" + v.alcohol + "h" + v.helper };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], hit = OUT[v.alcohol - 1][v.helper - 1], vi = t.lang === "vi";
      function text(x, y, s, size, colour, anchor) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (anchor || "middle") + '" style="font-size:' + size + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>");
      }
      function bonds(d) { out.push('<path class="line" d="' + d + '"/>'); }
      // The bond from the carbon atom at (x, y) straight up to the group: plain, a wedge, or a hashed wedge.
      function stand(x, y, how, group) {
        var ink = group === "OH" || group === "OTs" ? OXYGEN : null, top = y - 24;
        function wedge(x0, x1) { out.push('<path class="vel" style="stroke-width:0.6" d="M' + t.f2(x0) + " " + t.f2(y) + "L" + t.f2(x1 - 3.5) + " " + t.f2(top) + "L" + t.f2(x1 + 3.5) + " " + t.f2(top) + 'Z"/>'); }
        function hash(x0, x1) {
          var d = "";
          for (var k = 1; k <= 6; k++) {
            var s = k / 6, w = 0.6 + 3 * s, cx = x0 + s * (x1 - x0), cy = y - 24 * s;
            d += "M" + t.f2(cx - w) + " " + t.f2(cy) + "L" + t.f2(cx + w) + " " + t.f2(cy);
          }
          bonds(d);
        }
        if (how === "plain") bonds("M" + t.f2(x) + " " + t.f2(y) + "V" + t.f2(top));
        if (how === "up") wedge(x, x);
        if (how === "back") hash(x, x);
        text(x, top - 5, group, 15, ink);
      }
      function molecule(x, y, group, how) {
        if (v.alcohol === 1) {
          bonds("M" + (x - 50) + " " + (y + 7) + "l25 -14l25 14l25 -14L" + (x + 41) + " " + (y + 2));
          text(x + 43, y + 13, group, 15, group === "OH" || group === "OTs" ? OXYGEN : null, "start");
        } else if (v.alcohol === 2) {
          var two = how === "both", l = two ? 20 : 25;
          (two ? [[x - 44, "up"], [x + 44, "back"]] : [[x, how]]).forEach(function (s) {
            var left = s[0] - 1.5 * l;
            bonds("M" + left + " " + (y + 14) + "l" + l + " -14l" + l + " 14l" + l + " -14");
            stand(left + l, y, s[1], group);
          });
          if (two) text(x, y + 10, "+", 14);
        } else {
          bonds("M" + (x - 26) + " " + (y + 8) + "L" + x + " " + y + "L" + (x + 26) + " " + (y + 8) + "M" + x + " " + y + "V" + (y + 28));
          stand(x, y, how, group);
        }
      }
      molecule(78, 74, "OH", v.alcohol === 2 ? "up" : "plain");
      text(78, 128, NAMES[v.alcohol - 1], 13);
      out.push('<path class="vel" style="fill:none" d="M158 74H236M228 69L236 74L228 79"/>');
      text(197, 60, HELPERS[v.helper - 1], 14);
      if (hit) {
        molecule(325, 74, hit[0], hit[1]);
        text(325, 128, hit[3], 13);
        text(197, 96, hit[2] ? (vi ? "C−O bị cắt" : "C−O breaks") : (vi ? "C−O còn" : "C−O stays"), 12, hit[2] ? "#BE123C" : "#1D4ED8");
      } else {
        out.push('<path d="M189 66L205 82M205 66L189 82" fill="none" stroke="#BE123C" stroke-width="3" stroke-linecap="round"/>');
        text(325, 79, v.helper === 1 ? (vi ? "không có gì xảy ra" : "nothing happens") : v.helper === 3 ? (vi ? "quá chật" : "too crowded") : (vi ? "không dùng" : "not used"), 14, "#BE123C");
      }
      HELPERS.forEach(function (h, k) {
        var x = 42 + 84 * k;
        if (k === v.helper - 1) out.push('<rect class="fill-soft" x="' + (x - 34) + '" y="156" width="68" height="30" rx="5"/>');
        text(x, 176, h, 13);
      });
      return out.join("");
    },
  };
})());
