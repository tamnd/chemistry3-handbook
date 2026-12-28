/* T3, chapter 4: twelve liquids and one invented solid in the room of the three Hansen parameters. See figure.yaml. */
chbFigure("svt-room-of-liquids", (function () {
  var S = chbSpace, W = 460, H = 430, CX = 230, CY = 236, K = 7.6, MID = [22, 8, 33], DOT = "#465B73", ROUND = "#6D28D9", REACH = 5;
  // name, name in Vietnamese, moving clouds, charged ends, hydrogen bonds
  var LIQUIDS = [["water", "nước", 15.5, 16.0, 42.3], ["ethanol", "ethanol", 15.8, 8.8, 19.4], ["2-propanol", "propan-2-ol", 15.8, 6.1, 16.4],
    ["1-butanol", "butan-1-ol", 16.0, 5.7, 15.8], ["acetone", "acetone", 15.5, 10.4, 7.0], ["ethyl acetate", "ethyl acetate", 15.8, 5.3, 7.2],
    ["butyl acetate", "butyl acetate", 15.8, 3.7, 6.3], ["toluene", "toluene", 18.0, 1.4, 2.0], ["heptane", "heptane", 15.3, 0, 0],
    ["hexane", "hexane", 14.9, 0, 0], ["limonene", "limonene", 17.2, 1.8, 4.3], ["dichloromethane", "dichloromethane", 17.0, 7.3, 7.1]];
  var SOLID = [16, 8, 12];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function far(q) { return Math.sqrt(4 * (q[2] - SOLID[0]) * (q[2] - SOLID[0]) + (q[3] - SOLID[1]) * (q[3] - SOLID[1]) + (q[4] - SOLID[2]) * (q[4] - SOLID[2])); }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = LIQUIDS[v.liquid - 1], d = far(q);
      return { distance: d, clouds: q[2], ends: q[3], bonds: q[4], say: d < REACH ? "inside" : "outside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, j, k;
      function at(d, p, h) {
        var q = S.view([h - MID[0], p - MID[1], 2 * d - MID[2]], -v.turn, v.tilt);
        return [CX + K * q[0], CY - K * q[1], q[2]];
      }
      function line(a, b, style) { return '<path class="axis" d="M' + t.f2(a[0]) + " " + t.f2(a[1]) + "L" + t.f2(b[0]) + " " + t.f2(b[1]) + '" style="fill:none;' + style + '"/>'; }
      function text(x, y, s, anchor, hex, size) {
        return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '" style="' + (hex ? "fill:" + hex + ";" : "") + (hex === "#fff" ? "stroke:none;" : "") + (size ? "font-size:" + size + "px" : "") + '">' + s + "</text>";
      }
      function axis(o, q, s) { return Math.abs(q[0] - o[0]) + Math.abs(q[1] - o[1]) < 30 ? "" : text(clamp(q[0], 14, W - 16), clamp(q[1] + 4, 60, H - 10), 'δ<tspan dy="3" style="font-size:10px">' + s + "</tspan>", "middle"); }
      var D = [14, 19], P = [0, 16], B = [0, 44], faint = "stroke-opacity:.35;stroke-width:.8", strong = "stroke-width:1.2";
      for (i = 0; i < 2; i++) {
        for (j = 0; j < 2; j++) {
          out += line(at(D[i], P[j], 0), at(D[i], P[j], 44), i + j ? faint : strong) + line(at(D[i], 0, B[j]), at(D[i], 16, B[j]), i + j ? faint : strong);
          out += line(at(14, P[i], B[j]), at(19, P[i], B[j]), i + j ? faint : strong);
        }
      }
      for (k = 10; k < 44; k += 10) out += line(at(14, 0, k), at(19, 0, k), faint);
      for (k = 15; k < 19; k++) out += line(at(k, 0, 0), at(k, 0, 44), faint);
      out += axis(at(14, 0, 0), at(14, 0, 46), "H") + axis(at(14, 0, 0), at(14, 18.2, 0), "P") + axis(at(14, 0, 0), at(20, 0, 0), "D");
      var chosen = LIQUIDS[v.liquid - 1], s = at(SOLID[0], SOLID[1], SOLID[2]), c = at(chosen[2], chosen[3], chosen[4]), marks = [];
      LIQUIDS.forEach(function (q, n) {
        var a = at(q[2], q[3], q[4]), on = n === v.liquid - 1;
        out += line(at(q[2], 0, q[4]), a, "stroke:" + ink(DOT) + ";stroke-width:.8");
        marks.push([on ? 1e6 : a[2], '<circle cx="' + t.f2(a[0]) + '" cy="' + t.f2(a[1]) + '" r="8" style="fill:' + (on ? ROUND : DOT) + ';stroke:#fff;stroke-width:1"/>' + text(a[0], a[1] + 3.6, n + 1, "middle", "#fff", 10)]);
      });
      out += line(at(SOLID[0], 0, SOLID[2]), s, "stroke:" + ink(ROUND) + ";stroke-width:1.2") + line(s, c, "stroke:" + ink(ROUND) + ";stroke-width:1.6;stroke-dasharray:3 3");
      marks.push([s[2], '<rect x="' + t.f2(s[0] - 6) + '" y="' + t.f2(s[1] - 6) + '" width="12" height="12" style="fill:' + ROUND + ';stroke:#fff;stroke-width:1"/>']);
      marks.sort(function (a, b) { return a[0] - b[0]; });
      out += marks.map(function (x) { return x[1]; }).join("");
      out += text(12, 20, v.liquid + ", " + chosen[vi ? 1 : 0], "start", ink(ROUND));
      out += '<rect x="' + (W - 128) + '" y="10" width="11" height="11" style="fill:' + ROUND + '"/>' + text(W - 112, 20, vi ? "chất rắn" : "the solid", "start");
      return out + text(12, 38, vi ? "Bảng năm 2021, chất rắn là tưởng tượng." : "Table of 2021, the solid is invented.", "start");
    }
  };
})());
