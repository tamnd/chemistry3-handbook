/* T1, chapter 3: a row of locks (unknown numbers) and a row of keys (new equations), and what is left over; see figure.yaml. */
chbFigure("mbl-add-a-number", (function () {
  var W = 460, H = 210, GREEN = "#15803D", GREY = "#6B7280";
  function mid(k) { return 120 + 58 * k; }
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (extra || "") + '">' + s + "</text>"; }
  function lock(x, y, open) {
    var ink = open ? GREEN : GREY;
    return '<path d="M' + (x - 9) + " " + y + "v-9a9 9 0 0 1 18 0" + (open ? "v2" : "v9") + '" fill="none" stroke="' + ink + '" stroke-width="3"' + (open ? ' transform="translate(0 -6)"' : "") + '/><rect x="' + (x - 14) + '" y="' + y + '" width="28" height="22" rx="3" fill="' + ink + '" fill-opacity="0.3" stroke="' + ink + '" stroke-width="1.6"/><circle cx="' + x + '" cy="' + (y + 9) + '" r="2.6" fill="' + ink + '"/><path d="M' + x + " " + (y + 9) + 'v7" stroke="' + ink + '" stroke-width="2"/>';
  }
  function key(x, y, used) {
    var ink = used ? GREEN : GREY;
    return '<g fill="none" stroke="' + ink + '" stroke-width="2.6"><circle cx="' + x + '" cy="' + y + '" r="7"/><path d="M' + x + " " + (y + 7) + "v22m0 -1h7m-7 -7h5" + '"/></g>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = Math.round(v.unknown) - Math.round(v.fresh);
      return { free: f, say: f > 0 ? "missing" : f === 0 ? "fits" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = Math.round(v.unknown), b = Math.round(v.fresh), k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += text(8, 50, vi ? "số chưa biết" : "unknown", "start") + text(8, 122, vi ? "phương trình" : "equations", "start");
      for (k = 0; k < a; k++) out += lock(mid(k), 36, k < b);
      for (k = 0; k < b; k++) out += key(mid(k), 104, k < a);
      for (k = 0; k < Math.min(a, b); k++) out += '<line x1="' + mid(k) + '" x2="' + mid(k) + '" y1="62" y2="92" stroke="' + GREEN + '" stroke-width="1.4"/>';
      out += text(W / 2, 170, "f = " + a + " − " + b + " = " + (m.free < 0 ? "−" + -m.free : m.free), "middle", ";font-size:16px;font-weight:bold");
      return out + text(W / 2, 194, m.free > 0 ? (vi ? "còn thiếu " + m.free + " con số" : m.free === 1 ? "one number is missing" : m.free + " numbers are missing") : m.free === 0 ? (vi ? "một đáp số" : "one answer") : (vi ? "thừa " + -m.free + " chìa để kiểm tra" : m.free === -1 ? "one key left for a test" : -m.free + " keys left for tests"));
    },
  };
})());
