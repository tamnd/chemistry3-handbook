/* T1, chapter 5: the ammonia loop opens line by line, first round the whole plant; see figure.yaml. */
chbFigure("rec-nine-lines", (function () {
  var W = 480, H = 280, LINE = "#D9480F", BACK = "#6D28D9", GREEN = "#0F766E", OUT = "#8F5B00", Y = 120;
  var FEED = 99, ARGON = 1, SHARE = 0.1, X = 0.2;
  var purge = ARGON / SHARE, lost = purge - ARGON, used = FEED - lost, made = used / 2, before = used / X, after = before - used, five = after / (1 - SHARE), back = five - purge;
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (extra || "") + '">' + s + "</text>"; }
  function mark(x, y, n) { return '<path class="bg" d="M' + x + " " + (y - 10) + 'l10 10l-10 10l-10 -10z"/><path class="axis" d="M' + x + " " + (y - 10) + 'l10 10l-10 10l-10 -10z"/>' + text(x, y + 4, n); }
  function go(d, colour) { return '<path d="' + d + '" fill="none" stroke-width="1.8" ' + (colour ? 'stroke="' + colour + '"' : 'class="axis"') + "/>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.round(v.line);
      return { known: s < 1 ? 1 : s < 4 ? 2 : s < 7 ? 3 : s < 8 ? 4 : s < 10 ? 5 : 7, say: "l" + s };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = Math.round(v.line), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function n(x, d) { var a = x.toFixed(d === undefined ? 1 : d); return vi ? a.replace(".", ",") : a; }
      var whole = s >= 1 && s <= 4 || s === 9, reactor = s === 5 || s === 6;
      if (whole) out += '<rect x="56" y="30" width="366" height="152" rx="10" fill="none" stroke="' + LINE + '" stroke-width="2.4" stroke-dasharray="2 4"/>';
      if (reactor) out += '<rect x="172" y="88" width="76" height="64" rx="10" fill="none" stroke="' + LINE + '" stroke-width="2.4" stroke-dasharray="2 4"/>';
      if (s === 7) out += '<rect x="279" y="88" width="68" height="64" rx="10" fill="none" stroke="' + LINE + '" stroke-width="2.4" stroke-dasharray="2 4"/>';
      if (s === 8) out += '<circle cx="396" cy="' + Y + '" r="17" fill="none" stroke="' + LINE + '" stroke-width="2.4" stroke-dasharray="2 4"/>';
      if (s === 10) out += '<circle cx="100" cy="' + Y + '" r="17" fill="none" stroke="' + LINE + '" stroke-width="2.4" stroke-dasharray="2 4"/>';
      out += go("M6 120H93M107 120H182M238 120H285M341 120H389M86 116L93 120L86 124M175 116L182 120L175 124M278 116L285 120L278 124M382 116L389 120L382 124");
      out += go("M403 120H470M470 113V127", OUT) + go("M313 138V196M309 189L313 196L317 189", GREEN) + go("M396 113V60H100V113M96 106L100 113L104 106", BACK);
      out += '<rect class="axis" x="182" y="102" width="56" height="36"/><rect class="axis" x="285" y="102" width="56" height="36"/>' + text(210, 124, vi ? "p.ứng" : "react") + text(313, 124, vi ? "tách" : "part");
      out += '<circle class="axis" cx="100" cy="120" r="7"/><circle class="axis" cx="396" cy="120" r="7"/>' + text(100, 152, vi ? "trộn" : "mix") + text(396, 152, vi ? "chia" : "split");
      out += mark(34, Y, 1) + mark(142, Y, 2) + mark(261, Y, 3) + mark(313, 164, 4) + mark(365, Y, 5) + mark(440, Y, 6) + mark(248, 60, 7);
      var bold = ";font-weight:bold";
      out += text(6, 100, "100 mol", "start", bold);
      if (s >= 1) out += text(474, 100, n(purge) + " mol", "end", bold);
      if (s >= 4) out += text(328, 200, n(made) + " mol", "start", bold);
      if (s >= 5) out += text(142, 100, s === 10 ? "490 mol" : n(before, 0), "middle", bold);
      if (s >= 6) out += text(261, 100, s === 10 ? "445 mol" : n(after, 0), "middle", bold);
      if (s >= 7) out += text(370, 100, n(five, 0), "middle", bold);
      if (s >= 8) out += text(248, 44, n(back, 0) + " mol", "middle", bold);
      if (s >= 5 && s < 10) out += text(142, 168, vi ? "2 và 3: chỉ tính N₂, H₂" : "2 and 3: only N₂ and H₂");
      var sums = [["", ""], ["1.00 / 0.10 = 10.0 mol", "1,00 / 0,10 = 10,0 mol"], ["10.0 − 1.0 = 9.0 mol", "10,0 − 1,0 = 9,0 mol"], ["99.0 − 9.0 = 90.0 mol", "99,0 − 9,0 = 90,0 mol"], ["90.0 / 2 = 45.0 mol", "90,0 / 2 = 45,0 mol"],
        ["90.0 / 0.20 = 450 mol", "90,0 / 0,20 = 450 mol"], ["450 − 90 = 360 mol", "450 − 90 = 360 mol"], ["360 / 0.90 = 400 mol", "360 / 0,90 = 400 mol"], ["400 − 10 = 390 mol", "400 − 10 = 390 mol"], ["90.0 / 99.0 = 90.9 percent", "90,0 / 99,0 = 90,9 %"],
        ["99 + 351 = 450 mol,   1 + 39 = 40 mol", "99 + 351 = 450 mol,   1 + 39 = 40 mol"]];
      var names = [["the sheet is empty", "tờ giấy còn trống"], ["purge", "dòng xả"], ["N₂ and H₂ in the purge", "N₂ và H₂ trong dòng xả"], ["used up", "đã phản ứng"], ["ammonia", "amoniac"], ["N₂ and H₂ before the reactor", "N₂ và H₂ trước thiết bị phản ứng"], ["left after the reactor", "còn lại sau thiết bị phản ứng"], ["stream 5", "dòng 5"],
        ["recycle", "dòng tuần hoàn"], ["the plant uses", "cả nhà máy dùng được"], ["check at the mixing point", "kiểm tra tại điểm trộn"]];
      out += text(240, 232, (s && s < 10 ? s + ". " : "") + names[s][vi ? 1 : 0]) + text(240, 256, sums[s][vi ? 1 : 0], "middle", bold + ";fill:" + (s === 10 ? GREEN : LINE));
      return out;
    },
  };
})());
