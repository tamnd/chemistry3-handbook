/* P5, chapter 2: the reader moves the bond of nitrogen or of carbon monoxide. The still picture is figs/P5/p5-02-swinging-charge.py. */
chbFigure("swinging-charge", (function () {
  var W = 420, H = 300, MID = 210, SLOPE = 0.0318, REST = [109.8, 112.8], X0 = 60, X1 = 380, Y0 = 180, Y1 = 270;
  function atom(x, y, s, fill) { return '<circle cx="' + x + '" cy="' + y + '" r="20" fill="' + fill + '" stroke="#1F2937"/><text class="lab" x="' + x + '" y="' + (+y + 5) + '" text-anchor="middle" style="stroke:none;font-size:15px">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var co = v.pair === 2, d = co ? SLOPE * v.move : 0;
      return { bond: REST[v.pair - 1] + v.move, change: d, say: !co ? "same" : v.move === 0 ? "rest" : "swing" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", co = v.pair === 2, half = 76 + 2 * v.move, at = MID + 65 * m.change, k, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function X(d) { return t.f2(X0 + (X1 - X0) * (d + 12) / 24); }
      function Y(d) { return t.f2((Y0 + Y1) / 2 - (Y1 - Y0) / 2 * d / 0.4); }
      out.push('<text class="lab" x="' + MID + '" y="18" text-anchor="middle">' + (co ? (vi ? "carbon monoxide" : "carbon monoxide") : (vi ? "nitrogen" : "nitrogen")) + "</text>");
      out.push('<line x1="' + t.f2(MID - half) + '" x2="' + t.f2(MID + half) + '" y1="62" y2="62" stroke="#6B7280" stroke-width="5"/><line x1="' + MID + '" x2="' + MID + '" y1="30" y2="104" stroke="#6B7280" stroke-dasharray="4 4"/>');
      out.push(atom(t.f2(MID - half), 62, co ? "C" : "N", co ? "#A8A8A8" : "#8DB0E8") + atom(t.f2(MID + half), 62, co ? "O" : "N", co ? "#E58B8B" : "#8DB0E8"));
      out.push('<circle cx="' + t.f2(at) + '" cy="62" r="6" fill="#FFFFFF" stroke="#111827" stroke-width="1.5"/><circle cx="' + t.f2(at) + '" cy="62" r="2.5" fill="#111827"/>');
      out.push('<text class="num" x="' + MID + '" y="120" text-anchor="middle">' + (vi ? "chấm tròn: tâm điện tích, vẽ phóng đại" : "ring: the centre of the charge, its way drawn larger") + "</text>");
      out.push('<text class="lab" x="' + X0 + '" y="' + (Y0 - 18) + '">' + (vi ? "độ biến đổi của lưỡng cực, D" : "change of the dipole, D") + "</text>");
      for (k = -12; k <= 12; k += 6) out.push('<line class="grid" x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + X(k) + '" y="' + (Y1 + 14) + '" text-anchor="middle">' + (k < 0 ? "−" + -k : k) + "</text>");
      for (k = -1; k <= 1; k++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(0.4 * k) + '" y2="' + Y(0.4 * k) + '"/><text class="num" x="' + (X0 - 10) + '" y="' + t.f2(+Y(0.4 * k) + 4) + '" text-anchor="end">' + (k < 0 ? "−" : "") + t.num(0.4 * Math.abs(k), 1) + "</text>");
      out.push('<line x1="' + X(-12) + '" x2="' + X(12) + '" y1="' + Y(co ? -12 * SLOPE : 0) + '" y2="' + Y(co ? 12 * SLOPE : 0) + '" stroke="#C2410C" stroke-width="2.5"/><circle cx="' + X(v.move) + '" cy="' + Y(m.change) + '" r="6" fill="#C2410C"/>');
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y1 + 27) + '" text-anchor="end">' + (vi ? "độ dãn của liên kết, pm" : "stretch of the bond, pm") + "</text>");
      return out.join("");
    },
  };
})());
