/* M1, chapter 8: ten units and a living end, warmed step by step; see figure.yaml.
   The still picture is figs/M1/m1-08-heat-until-it-lets-go.py. */
chbFigure("heat-until-it-lets-go", (function () {
  var W = 400, H = 220, BLUE = "#1D4ED8", RED = "#BE123C", R = 8.314462618;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function part(t) { return Math.min(1, Math.exp(-70000 / (R * (t + 273.15)) + 104 / R)); }
  function up(t) { return 186 - (146 * (t - 25)) / 400; }
  var SPOTS = [[176, 60], [232, 88], [268, 48], [204, 128], [262, 140], [180, 168], [236, 172], [276, 104], [218, 46]];
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = part(v.t), free = Math.min(9, Math.round(10 * x));
      return { part: Math.round(1000 * x) / 10, free: free, say: x >= 1 ? "gone" : free ? "some" : "whole" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, n = 10 - m.free, d = "", x, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="40" y="24" width="240" height="166" rx="12" fill="none" stroke-width="1.6" ' + ink("stroke", "#52525B") + "/>");
      for (i = 0; i < n; i++) { x = i % 2 ? 96 : 84; y = 178 - 15 * i; d += (i ? "L" : "M") + x + " " + y; }
      out.push('<path d="' + d + '" fill="none" stroke-width="2" ' + ink("stroke", "#374151") + "/>");
      for (i = 0; i < n; i++) {
        x = i % 2 ? 96 : 84;
        y = 178 - 15 * i;
        if (i === n - 1) out.push('<circle cx="' + x + '" cy="' + y + '" r="10" fill="none" stroke-width="2" ' + ink("stroke", RED) + '/><circle cx="' + x + '" cy="' + y + '" r="5" fill="' + RED + '"/>');
        else out.push('<circle cx="' + x + '" cy="' + y + '" r="7" fill="' + BLUE + '"/>');
      }
      for (i = 0; i < m.free; i++) out.push('<circle cx="' + SPOTS[i][0] + '" cy="' + SPOTS[i][1] + '" r="7" fill="none" stroke-width="2" ' + ink("stroke", BLUE) + "/>");
      out.push(text("num", 168, 208, m.free + (vi ? " trong 10 tự do" : " of 10 are free")));
      // the thermometer with a mark at the ceiling
      out.push('<rect x="306" y="30" width="12" height="160" rx="6" fill="none" stroke-width="1.4" ' + ink("stroke", "#52525B") + "/>");
      out.push('<rect x="309" y="' + up(v.t).toFixed(1) + '" width="6" height="' + (189 - up(v.t)).toFixed(1) + '" rx="3" fill="#B91C1C"/>');
      out.push('<path d="M302 ' + up(400).toFixed(1) + 'H322" stroke-width="2" ' + ink("stroke", "#374151") + "/>");
      out.push(text("num", 325, up(400) + 4, vi ? "trần 400" : "ceiling 400", "start"), text("num", 312, 208, v.t + " °C"));
      return out.join("");
    },
  };
})());
