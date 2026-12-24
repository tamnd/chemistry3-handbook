/* O2, chapter 6: seven C-H acids on one ladder, and a line that the reader moves. The still twin is figs/O2/o2-06-forty-powers.py. The number of
   methane is an estimate. */
chbFigure("forty-powers", (function () {
  var W = 420, H = 238, METHANE = 56, RT10 = 5.708, Y = 110, TEAL = "#0F6868";
  // the acid number, the name in two languages, and the side of the scale (1 is above) with the row
  var ACIDS = [[8.95, "pentane-2,4-dione", "pentane-2,4-dione", 1, 3], [10.68, "ethyl 3-oxobutanoate", "ethyl 3-oxobutanoate", -1, 3], [16.7, "ethanal", "ethanal", 1, 1],
    [19.3, "acetone", "acetone", -1, 1], [25.6, "ethyl acetate", "ethyl acetate", 1, 2], [28.4, "acetamide", "acetamide", -1, 2], [METHANE, "methane", "methane", 1, 1]];

  function at(v) { return 16 + (v - 5) * 7.1; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function region(v) { return v < 13.5 ? "between" : v < 22.5 ? "beside" : v < 31 ? "ester" : v < 54 ? "empty" : "methane"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { powers: METHANE - v.v, energy: RT10 * (METHANE - v.v), say: region(v.v) }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, x = at(v.v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(px, py, s, anchor, more) {
        out.push('<text class="lab" text-anchor="' + anchor + '" x="' + t.f2(px) + '" y="' + t.f2(py) + '" ' + (more || 'style="font-size:13px"') + ">" + s + "</text>");
      }
      out.push('<rect x="' + t.f2(x) + '" y="' + (Y - 6) + '" width="' + t.f2(at(METHANE) - x) + '" height="12" fill="' + TEAL + '" fill-opacity="0.25"/>');
      out.push('<line class="axis" x1="' + (at(5) - 6) + '" y1="' + Y + '" x2="' + (at(60) + 6) + '" y2="' + Y + '"/>');
      out.push('<path fill="none" stroke-width="1.8" ' + ink("stroke", TEAL) + ' d="M' + t.f2(x) + " 196V28H" + t.f2(at(METHANE)) + "V" + (Y - 38) + '"/>');
      ACIDS.forEach(function (a) {
        var px = at(a[0]), far = a[3] * 18 * a[4], near = Math.abs(a[0] - v.v) < 0.35;
        out.push('<line class="muted" x1="' + t.f2(px) + '" y1="' + Y + '" x2="' + t.f2(px) + '" y2="' + t.f2(Y - far) + '"/>');
        out.push('<circle cx="' + t.f2(px) + '" cy="' + Y + '" r="' + (near ? 5.5 : 4) + '" ' + ink("fill", TEAL) + "/>");
        text(a[0] < 12 ? px - 6 : px, Y - far + (a[3] === 1 ? -5 : 14), a[1 + vi], a[0] < 12 ? "start" : "middle", 'style="font-size:13px' + (near ? ";font-weight:bold" : "") + '"');
      });
      for (var n = 10; n <= 60; n += 10) {
        out.push('<line class="tick" x1="' + t.f2(at(n)) + '" y1="196" x2="' + t.f2(at(n)) + '" y2="201"/>');
        text(at(n), 215, n, "middle");
      }
      out.push('<line class="axis" x1="' + (at(5) - 6) + '" y1="196" x2="' + (at(60) + 6) + '" y2="196"/>');
      text(at(32.5), 232, vi ? "chỉ số acid: mỗi bậc là mười lần" : "acid number: each step is a factor of ten", "middle", 'style="font-size:12px"');
      var mid = Math.max(70, Math.min(350, (x + at(METHANE)) / 2));
      text(mid, 20, m.powers.toFixed(1).replace(".", vi ? "," : ".") + (vi ? " bậc" : " powers"), "middle", ink("fill", TEAL).replace('style="', 'style="font-size:14px;'));
      return out.join("");
    },
  };
})());
