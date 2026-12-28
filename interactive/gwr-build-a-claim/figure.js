/* T3, chapter 12: a claim that gets its parts one after the other, and the 64 invented bottles that fit it. See figure.yaml. */
chbFigure("gwr-build-a-claim", (function () {
  var W = 460, H = 270, STEP = [0.2, 0, -0.1, -0.3], NEAR = [14, 18, 22, 26];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function bottles() {
    var out = [], a, b, k;
    for (a = 0; a < 4; a++) for (b = 0; b < 4; b++) for (k = 0; k < 4; k++) out.push([16 * (1 + STEP[a]), 4 * (1 + STEP[b]), NEAR[k]]);
    return out;
  }
  function fit(b, v) {
    var now = b[0] + b[1], less = now < 20, near = now < b[2];
    if (v.parts === 0) return b[0] < 16 || b[1] < 4 || less || near;
    if (v.parts === 1) return less || near;
    if (v.parts === 2) return less;
    return 1 - now / 20 >= v.percent / 100 - 1e-9;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = bottles().filter(function (b) { return fit(b, v); }).length;
      return { fits: n, out: 64 - n, say: v.parts === 0 ? "empty" : v.parts < 3 ? "some" : n === 0 ? "none" : v.parts === 3 ? "much" : "ask" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', full = ink("#465B73"), lines, k;
      bottles().forEach(function (b, i) {
        var ok = fit(b, v), x = 30 + 19 * (i % 8), y = 48 + 24 * Math.floor(i / 8);
        out += '<circle cx="' + x + '" cy="' + y + '" r="6.5" style="stroke:' + full + ";stroke-width:1.2;fill:" + (ok ? full : "none") + '"/>';
      });
      out += '<text class="lab" x="23" y="24" text-anchor="start">' + t.num(m.fits, 0) + (vi ? " trên 64 chai hợp với câu này" : " of 64 bottles fit the claim") + "</text>";
      lines = vi ? ["Ít nhựa hơn", "cả chai, tính cả nắp", "so với chai của chúng tôi năm 2020", "ít hơn từ " + t.num(v.percent, 0) + " % trở lên", "có báo cáo cân đo để xem"]
        : ["Less plastic", "the whole bottle with its cap", "than our bottle of 2020", t.num(v.percent, 0) + " % less, or more than that", "with a report that you can read"];
      for (k = 0; k < 5; k++) {
        var on = k <= v.parts, y = 58 + 40 * k;
        out += '<rect x="200" y="' + (y - 19) + '" width="248" height="30" rx="5" style="fill:none;stroke:' + (on ? full : ink("#BE123C")) + ";stroke-width:1.2" + (on ? "" : ";stroke-dasharray:5 4") + '"/>';
        out += '<text class="lab" x="210" y="' + y + '" text-anchor="start"' + (on ? "" : ' style="fill:' + ink("#BE123C") + '"') + ">" + (on ? lines[k] : vi ? "không nói" : "not said") + "</text>";
      }
      return out;
    }
  };
})());
