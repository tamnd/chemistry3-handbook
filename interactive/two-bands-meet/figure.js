/* S15, chapter 12: the band of a prediction and the band of a result.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-12-two-bands-meet.py. */
chbFigure("two-bands-meet", (function () {
  var W = 400, H = 200, SAID = "#B45309", SEEN = "#1D4ED8", A = 1.6, B = 3.4, X0 = 20, X1 = 380, LOW = 4.95 / 84.01 * 44.01, HIGH = 5.05 / 84.01 * 44.01;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, side) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
  function px(v) { return X0 + (v - A) * (X1 - X0) / (B - A); }
  function bar(lo, hi, y, hex) {
    return '<rect x="' + px(lo).toFixed(2) + '" y="' + y + '" width="' + (px(hi) - px(lo)).toFixed(2) + '" height="22" ' + ink("fill", hex) + ' fill-opacity="0.6"/>';
  }
  function down(v) { return '<line stroke-width="1" stroke-dasharray="4 3" ' + ink("stroke", SAID) + ' x1="' + px(v).toFixed(2) + '" y1="52" x2="' + px(v).toFixed(2) + '" y2="150"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lo = v.x - v.w, hi = v.x + v.w, meet = hi >= LOW && lo <= HIGH;
      return { lo: lo, hi: hi, say: !meet ? "apart" : v.w > 0.3 ? "wide" : "meet" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, q;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", px((LOW + HIGH) / 2), 20, vi ? "dự đoán" : "prediction") + bar(LOW, HIGH, 30, SAID) + down(LOW) + down(HIGH));
      out.push(bar(m.lo, m.hi, 100, SEEN) + '<circle cx="' + px(v.x).toFixed(2) + '" cy="111" r="3.5" ' + ink("fill", SEEN) + "/>");
      out.push(text("lab", px(1.65), 92, (vi ? "cái cân: " : "scale: ") + t.num(v.x, 2) + " \u00b1 " + t.num(v.w, 2) + " g", "start"));
      out.push('<line class="axis" x1="' + (X0 - 8) + '" y1="150" x2="' + (X1 + 8) + '" y2="150"/>');
      for (k = 0; k <= 4; k++) {
        q = 1.8 + 0.4 * k;
        out.push('<line class="axis" x1="' + px(q).toFixed(1) + '" y1="146" x2="' + px(q).toFixed(1) + '" y2="154"/>' + text("lab", px(q), 170, t.num(q, 1)));
      }
      out.push(text("lab", 200, 190, vi ? "gam khí bay đi" : "grams of gas"));
      return out.join("");
    },
  };
})());
