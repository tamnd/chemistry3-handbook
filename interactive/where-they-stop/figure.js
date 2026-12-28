/* P10, chapter 12: where atoms with one hold decay along a channel that gets colder; see figure.yaml. The still picture is figs/P10/p10-12-channel.py (where). */
chbFigure("where-they-stop", (function () {
  var W = 420, H = 250, TEAL = "#0F6868", GREY = "#4B5563", BLUE = "#1D4ED8", RED = "#BE123C", GOLD = "#E0AC2B", ICE = "#7CC4EA";
  var COUNT = [0, 33, 39, 52, 61, 62, 64], WARMTH = [21, 21, -7, -32, -121, -135, -160], R = 8.314462618e-3;
  function celsius(k) {
    var i = 1;
    while (COUNT[i] < k) i += 1;
    return WARMTH[i - 1] + (WARMTH[i] - WARMTH[i - 1]) * (k - COUNT[i - 1]) / (COUNT[i] - COUNT[i - 1]);
  }
  function stops(hold) {
    var left = 1, out = [], k, T, gas, wall, stay;
    for (k = 1; k <= 64; k += 1) {
      T = celsius(k) + 273.15;
      gas = 2e-3 / Math.sqrt(8000 * R * T / (Math.PI * 0.289));
      wall = 1e-13 * Math.exp(hold / (R * T));
      stay = Math.pow(0.5, 0.4 / 32 * (1 + wall / gas) / 2.4);
      out.push(left * (1 - stay));
      left *= stay;
    }
    return { bars: out, left: left };
  }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(x, y, s, a) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function px(k) { return 18 + 6 * (k - 1); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = stops(v.hold), warm = 0, k;
      for (k = 0; k < 32; k += 1) warm += 100 * s.bars[k];
      return { warm: warm, cold: 100 - warm - 100 * s.left, away: 100 * s.left, say: s.left > 0.5 ? "away" : warm > 99 ? "door" : warm > 80 ? "warm" : warm > 20 ? "both" : "cold" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = stops(v.hold), top = Math.max.apply(null, s.bars), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, c, h;
      // the places from the experiment
      out.push('<circle cx="24" cy="38" r="6" style="' + ink("fill", GREY) + '"/>', text(34, 42, vi ? "chì" : "lead", "start"));
      out.push('<rect x="91" y="32" width="12" height="12" style="' + ink("fill", BLUE) + '"/>', text(108, 42, vi ? "thủy ngân" : "mercury", "start"));
      out.push('<path d="M387 31 l 7 13 l -14 0 z" style="' + ink("fill", RED) + '"/>', text(374, 42, "radon", "end"));
      out.push(text(18, 18, vi ? "tìm thấy trong thí nghiệm" : "found in the experiment", "start"));
      for (k = 1; k <= 64; k += 1) {
        c = celsius(k);
        out.push('<rect x="' + px(k) + '" y="56" width="6" height="12" style="stroke-width:.4;fill-opacity:' + (c > 15 || c < -80 ? 0.85 : 0.3) + ";" + ink("fill", c < -80 ? ICE : GOLD) + ";" + ink("stroke", GREY) + '"/>');
        h = 105 * s.bars[k - 1] / top;
        if (h > 0.3) out.push('<rect x="' + (px(k) + 0.6) + '" y="' + (206 - h).toFixed(1) + '" width="4.8" height="' + h.toFixed(1) + '" style="fill-opacity:.7;' + ink("fill", TEAL) + '"/>');
      }
      out.push(text(66, 84, "21 °C"), text(290, 84, vi ? "lạnh dần" : "colder and colder"), text(384, 84, vi ? "băng" : "ice"));
      out.push('<line x1="18" y1="206" x2="402" y2="206" style="stroke-width:1.2;' + ink("stroke", GREY) + '"/>');
      [1, 16, 32, 48, 64].forEach(function (j) { out.push(text(px(j) + 3, 222, String(j))); });
      out.push(text(210, 240, vi ? "số thứ tự của ô đếm (mô hình)" : "number of the counter (model)"));
      return out.join("");
    },
  };
})());
