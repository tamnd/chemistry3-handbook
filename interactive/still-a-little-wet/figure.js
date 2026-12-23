/* S15, chapter 8: a powder that dries on a scale, a model. The numbers are in figure.yaml.
   The still twin is figs/S15/s15-08-still-a-little-wet.py. */
chbFigure("still-a-little-wet", (function () {
  var W = 440, H = 250, MARK = "#0F6868", WATER = "#0369A1", X0 = 170, X1 = 410, Y0 = 205, DRY = 0.87, WET = 0.25;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>"; }
  function mass(t) { return DRY + WET * Math.pow(2, -t); }
  function X(t) { return X0 + (X1 - X0) * t / 8; }
  function Y(m) { return Y0 - 480 * (m - 0.80); }
  function line(x1, y1, x2, y2, more) { return "<line x1=\"" + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" ' + more + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = mass(v.t);
      return { m: m, y: 100 * m, say: m > 1 ? "over" : v.t < 6 ? "hidden" : "dry" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, pts = [], wet = (m.m - DRY) / WET;
      /* the scale with the powder, and drops for the water that is still in it */
      out.push('<rect class="axis" fill="none" x="14" y="170" width="100" height="34" rx="4"/><rect class="axis" fill="none" x="20" y="163" width="88" height="7" rx="2"/>');
      out.push(text(64, 192, t.num(m.m, 2) + " g"));
      out.push('<path class="axis" fill="#9CA3AF" fill-opacity="0.35" d="M24 163 Q44 112 64 112 Q84 112 104 163 Z"/>');
      for (k = 0; k < 8; k++) {
        if (k < Math.round(8 * wet)) out.push("<circle " + ink("fill", WATER) + ' fill-opacity="0.7" cx="' + (38 + 7.4 * k) + '" cy="' + [150, 136, 152, 124, 142, 128, 150, 146][k] + '" r="4"/>');
      }
      out.push(text(64, 225, vi ? "chấm: nước" : "dots: water"));
      /* the graph */
      for (k = 0; k <= 3; k++) {
        out.push(line(X0, Y(0.8 + 0.1 * k), X1, Y(0.8 + 0.1 * k), 'class="ref"') + text(X0 - 6, Y(0.8 + 0.1 * k) + 4, t.num(0.8 + 0.1 * k, 1), "end"));
      }
      for (k = 0; k <= 8; k += 2) out.push(text(X(k), Y0 + 17, String(k)));
      out.push(line(X0, Y(1), X1, Y(1), ink("stroke", MARK) + ' stroke-width="2" stroke-dasharray="6 4"') + text(X1, Y(1) - 6, vi ? "lượng tính được, " + t.num(1, 2) + " g" : "the promise, " + t.num(1, 2) + " g", "end"));
      for (k = 0; k <= 40; k++) if (k / 40 * 8 <= v.t + 1e-9) pts.push(X(k / 5).toFixed(1) + "," + Y(mass(k / 5)).toFixed(1));
      pts.push(X(v.t).toFixed(1) + "," + Y(m.m).toFixed(1));
      out.push('<polyline fill="none" ' + ink("stroke", WATER) + ' stroke-width="2.5" points="' + pts.join(" ") + '"/>');
      out.push("<circle " + ink("fill", WATER) + ' cx="' + X(v.t).toFixed(1) + '" cy="' + Y(m.m).toFixed(1) + '" r="5"/>');
      out.push(line(X0, Y0, X1, Y0, 'class="axis"') + line(X0, Y0, X0, Y(1.14), 'class="axis"'));
      out.push(text((X0 + X1) / 2, 242, vi ? "thời gian, giờ" : "time in hours") + text(X0 - 28, 28, vi ? "khối lượng, g" : "mass in g", "start"));
      return out.join("");
    },
  };
})());
