/* O2, chapter 6: one base, one C-H acid, and the share of enolate. The still twin is figs/O2/o2-06-enolate-base-chooser.py. The list has these
   twelve pairs and no free choice. */
chbFigure("enolate-base-chooser", (function () {
  var W = 420, H = 222, BLUE = "#1D4ED8", TEAL = "#0F6868", Y = 92, X0 = 128, X1 = 400;
  var BASES = [[14.0, "hydroxide", "hydroxide"], [15.9, "ethoxide", "ethoxide"], [36, "amide base", "base amide"]];
  var ACIDS = [[8.95, "pentane-2,4-dione"], [16.7, "ethanal"], [19.3, "acetone"], [25.6, "ethyl acetate"]];
  var REST = 0.1;                                  // hydroxide in water that is left at rest, in mol/L
  var UP = "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079";

  function at(v) { return 20 + (v - 5) * 10.85; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function one(share, vi) {                        // a small share as "one in ..." with one digit
    var n = 1 / share, e = Math.floor(Math.log10(n)), d = Math.round(n / Math.pow(10, e));
    if (d === 10) { d = 1; e++; }
    var s = e < 4 ? String(d * Math.pow(10, e)) : (d === 1 ? "" : d + " \u00d7 ") + "10" + String(e).split("").map(function (k) { return UP[k]; }).join("");
    return (vi ? "một phần " : "one in ") + s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = BASES[v.base - 1][0] - ACIDS[v.acid - 1][0], r = v.base === 1 ? REST * Math.pow(10, d) : Math.pow(10, d / 2), s = r / (1 + r);
      return { power: d, share: 100 * s, say: s > 0.95 ? "all" : s > 0.1 ? "part" : "trace" };
    },
    draw: function (v, m, t) {
      var B = BASES[v.base - 1], A = ACIDS[v.acid - 1], vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function num(x) { return String(x).replace(".", vi ? "," : "."); }
      function text(x, y, s, anchor, hex, size) {
        out.push('<text class="lab" text-anchor="' + anchor + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' +
          (hex ? ink("fill", hex).replace('style="', 'style="font-size:' + (size || 14) + "px;") : 'style="font-size:' + (size || 14) + 'px"') + ">" + s + "</text>");
      }
      out.push('<line class="axis" x1="' + at(5) + '" y1="' + Y + '" x2="' + at(40) + '" y2="' + Y + '"/>');
      for (var n = 5; n <= 40; n += 5) {
        out.push('<line class="tick" x1="' + at(n) + '" y1="' + Y + '" x2="' + at(n) + '" y2="' + (Y + 5) + '"/>');
        text(at(n), Y + 19, n, "middle", "", 12);
      }
      text(at(22.5), Y + 35, vi ? "chỉ số acid" : "acid number", "middle", "", 12);
      // the base above, the C-H acid lower, each with its number; the words stay inside the picture
      var b = at(B[0]), a = at(A[0]);
      out.push('<line stroke-width="1.6" ' + ink("stroke", BLUE) + ' x1="' + t.f2(b) + '" y1="' + Y + '" x2="' + t.f2(b) + '" y2="34"/>');
      out.push("<polygon " + ink("fill", BLUE) + ' points="' + t.f2(b) + ",34 " + t.f2(b - 6) + ",23 " + t.f2(b + 6) + ',23"/>');
      out.push("<circle " + ink("fill", TEAL) + ' cx="' + t.f2(a) + '" cy="' + (Y - 7) + '" r="5.5"/>');
      text(b + (v.base === 3 ? -12 : 12), 31, B[1 + vi] + ", " + num(v.base === 1 ? "14.0" : B[0]), v.base === 3 ? "end" : "start", BLUE);
      text(a + (v.base === 3 && v.acid === 4 ? -10 : 10), Y - 20, A[1] + ", " + num(A[0]), v.base === 3 && v.acid === 4 ? "end" : "start", TEAL);
      // the share
      var s = m.share / 100, cut = X0 + s * (X1 - X0);
      text(X0 - 8, 164, vi ? "tỉ lệ enolate" : "share of enolate", "end", "", 13);
      out.push('<rect x="' + X0 + '" y="150" width="' + (X1 - X0) + '" height="20" fill="#6B7280" fill-opacity="0.2"/>');
      out.push('<rect x="' + X0 + '" y="150" width="' + t.f2(cut - X0) + '" height="20" fill="' + TEAL + '" fill-opacity="0.9"/>');
      out.push('<rect class="axis" x="' + X0 + '" y="150" width="' + (X1 - X0) + '" height="20"/>');
      var words = s < 0.01 ? one(s, vi) : s > 0.9999 ? (vi ? "hơn " : "more than ") + num("99.99") + " %" : num((100 * s).toFixed(s > 0.99 ? 2 : s < 0.1 ? 1 : 0)) + " %";
      text((X0 + X1) / 2, 188, words, "middle", TEAL);
      text((X0 + X1) / 2, 209, v.base === 1 ? num("0.1") + (vi ? " mol/L hydroxide ở trạng thái cân bằng" : " mol/L of hydroxide at rest") : (vi ? "lượng base bằng lượng acid" : "as much base as acid"), "middle", "", 12);
      return out.join("");
    },
  };
})());
