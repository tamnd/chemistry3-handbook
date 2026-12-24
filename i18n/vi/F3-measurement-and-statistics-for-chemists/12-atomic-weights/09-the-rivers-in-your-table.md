---
title: Những con sông trong bảng của bạn
source: content/F3-measurement-and-statistics-for-chemists/12-atomic-weights/09-the-rivers-in-your-table.md
source_hash: 09ba5780
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có bảng tính. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do chúng tôi tính bằng một chương trình.

## Câu hỏi

Ở @sec:awt-river-map bạn đã thấy một bản đồ có 391 chấm và phải tin lời chúng tôi. Bây giờ bạn có bảng số liệu trong tay. Các con sông của một nước lớn dùng bao nhiêu phần khoảng của hydrogen? Và vì sao nước ở nơi này nhẹ hơn nơi kia, khi cả hai nơi cao như nhau so với mặt biển?

Hãy viết hai phỏng đoán trước khi mở tệp. Nếu đếm xem mỗi delta có bao nhiêu lần, tôi sẽ thấy một ngọn đồi, hoặc ______. Mưa nhẹ nhất rơi vào tháng ______.

::: lab lab:awt-rivers (Những con sông trong bảng của bạn) {kind=data data=usgs-rivers-2000}

**Lấy số liệu.** Các bảng nằm trong `data/F3/usgs-rivers-2000/extract/` ở các tệp của cuốn sách này, lấy từ bản báo cáo [@usgsrivers2000]. Tệp `samples.csv` có một dòng cho mỗi mẫu: số của nơi lấy mẫu, ngày, và các delta của hydrogen và oxygen bằng phần nghìn. Tệp `stations.csv` có một dòng cho mỗi nơi: số, tên, bang, vĩ độ, kinh độ và độ cao. Kinh độ được đếm về phía tây, còn độ cao tính bằng foot. "nan" nghĩa là thiếu giá trị. Bản báo cáo ghi hai độ không đảm bảo đo chuẩn của một delta hydrogen là 2 ‰.

**Phần một, khoảng.**

1. Tìm delta thấp nhất và cao nhất của hydrogen trong `samples.csv`. Đổi cả hai thành nguyên tử khối bằng @der:awt-from-delta.
2. Chúng dùng phần nào của [1,00784; 1,00811]? Và giữa chúng xếp được bao nhiêu độ không đảm bảo đo chuẩn của một phép đo?

**Phần hai, các ngọn đồi.**

3. Đếm các delta theo từng lớp 10 ‰, từ $-200$ đến $+20$, và vẽ các cột. Hãy tả hình dạng ấy bằng một câu.
4. Gắn cho mỗi mẫu kinh độ của nơi lấy mẫu. Vẽ lại các cột, một lần cho những nơi ở phía đông của 100° và một lần cho những nơi ở phía tây.

**Phần ba, độ cao.**

5. Tính delta trung bình của mỗi nơi. Lấy những nơi nằm giữa 37° và 41° vĩ bắc, và bỏ những nơi không có độ cao. Đổi foot ra mét (1 foot là 0,3048 m).
6. Vẽ delta trung bình theo độ cao, và để bảng tính kẻ một đường thẳng qua các chấm. Mỗi 100 m thì chênh bao nhiêu phần nghìn? Bây giờ hãy kẻ một đường qua những nơi dưới 500 m, và một đường khác qua những nơi trên 1000 m. Đáp số của bạn đã thay đổi ra sao?
7. Có bốn nơi dưới 500 m mà trung bình thấp hơn $-70$ ‰. Hãy tìm tên của chúng. Các con sông ấy bắt nguồn từ đâu? Một tấm bản đồ sẽ giúp bạn.

**Phần bốn, các tháng.**

8. Với mỗi nơi có tám mẫu trở lên, lấy từng mẫu trừ đi trung bình của nơi ấy. Sau đó tìm trung bình của các hiệu này cho từng tháng.
9. Trước khi tin hình của mình, hãy nói vì sao bước 8 trừ đi trung bình của *nơi lấy mẫu*. Nếu không trừ thì có thể sai ở đâu?

:::

## So sánh

Hãy tự làm phần của bạn trước.

- **Khoảng.** Các delta đi từ $-198{,}3$ đến $+12{,}4$ ‰, và các nguyên tử khối đi từ 1,007951 đến 1,007984. Như thế là $3{,}3\times10^{-5}$, tức 12 phần trăm của khoảng. Một phép đo có độ không đảm bảo đo chuẩn 1 ‰, nên giữa hai đầu xếp được 210 độ như thế. Nếu bạn dùng trung bình của các nơi thì được $2{,}6\times10^{-5}$ và 10 phần trăm.
- **Các ngọn đồi.** Có hai ngọn (@fig:awt-data-histogram-rivers). Ngọn cao hơn ở khoảng $-50$ ‰, ngọn thấp hơn ở khoảng $-130$. Ở giữa thì ít hơn. Vạch 100° không tách chúng ra hẳn, nhưng nó cho thấy chúng là ai. Trung vị của các mẫu phía đông là $-44$ ‰, và của các mẫu phía tây là $-100$. Phần phía tây cũng rộng hơn nhiều. Nó gồm bờ biển ấm phía nam, bờ biển ướt phía bắc và các dãy núi cao.

::: figure fig:awt-data-histogram-rivers {fig=f3-12-data-histogram-rivers width=0.85}
Tất cả 4791 mẫu theo từng lớp 10 ‰. Các cột của miền đông đứng trên các cột của miền tây. Dữ liệu: [@usgsrivers2000].
:::

Bạn đã gặp hình dạng như thế bao giờ chưa? Nếu có ai chỉ đưa cho bạn trung bình của mọi mẫu, $-68$ ‰, và độ lệch chuẩn của chúng, 39 ‰, bạn sẽ nghĩ đến một ngọn đồi có đỉnh ở $-68$. Trong hình thật, đỉnh không nằm ở đó. Vậy hãy nhìn các cột trước khi tính trung bình.

- **Độ cao.** Còn lại 81 nơi. Một đường thẳng qua tất cả đi xuống 3,8 ‰ cho mỗi 100 m. Cục Khảo sát ghi 1,5 đến 4 ‰ cho sườn núi đón gió [@usgsranges2002, p. 5], nên có vẻ là khớp. Nhưng hãy nhìn các chấm trong @fig:awt-data-altitude. Chúng là hai đám, ở giữa không có gì, 49 nơi thấp và 32 nơi cao. Trong các nơi thấp, độ dốc là $+1{,}0 \pm 1{,}6$ ‰ cho mỗi 100 m, nên bạn không phân biệt được nó với 0. Trong các nơi cao, nó là $-1{,}0 \pm 0{,}5$. Đường dốc kia không đi theo các chấm trong đám nào cả. Nó chỉ nối đám này với đám kia. Mà các nơi cao khác các nơi thấp ở nhiều điều hơn là độ cao: tất cả đều ở sâu trong đất liền, trong núi hoặc sau núi. Vậy bảng này cho thấy miền tây cao thì nhẹ hơn, và không cho thấy bao nhiêu phần trong đó là do độ cao.

::: figure fig:awt-data-altitude {fig=f3-12-data-altitude width=0.85}
Độ cao và hydrogen giữa 37° và 41° vĩ bắc. Đường đứt đi qua cả 81 nơi. Hai đường liền đi qua các nơi thấp và qua các nơi cao. Bốn con sông màu đỏ bắt nguồn từ núi cao. Dữ liệu: [@usgsrivers2000].
:::

- **Bốn kẻ lạ.** Ba con sông ở California, là Sacramento tại Keswick, San Joaquin và Mokelumne, còn con thứ tư là Missouri tại St. Joseph. Trung bình của chúng đi từ $-75$ đến $-86$ ‰, trong khi 45 nơi thấp còn lại có trung bình $-45$ ‰. Cả bốn con sông bắt nguồn từ núi cao. Nước của chúng không rơi ở nơi người ta lấy đầy chai. Độ cao trong bảng thuộc về cây cầu, còn delta thuộc về vùng đất phía trên.
- **Các tháng.** @fig:awt-data-seasons có một làn sóng rõ ràng. Tháng nhẹ nhất là tháng Ba, thấp hơn trung bình của nơi lấy mẫu 4,8 ‰, và tháng nặng nhất là tháng Tám, cao hơn 4,5 ‰. Bạn có chờ đợi tháng Giêng không? Tháng Giêng thì tuyết rơi, nhưng phần lớn tuyết ở lại trên núi. Nó tới chân cầu khi nó tan. Mùa hè, nước từ tuyết cũ ít hơn. Ngoài ra, nước chảy chậm dưới nắng thì mất phần nhẹ của mình.

::: figure fig:awt-data-seasons {fig=f3-12-data-seasons width=0.85}
Một năm trong các con sông: 336 nơi có tám mẫu trở lên. Các thanh ngắn cho biết một độ không đảm bảo đo chuẩn của trung bình. Dữ liệu: [@usgsrivers2000].
:::

Bước 8 trừ đi trung bình của nơi lấy mẫu vì không phải nơi nào cũng được lấy mẫu vào mọi tháng. Nếu tháng Ba miền bắc lạnh gửi nhiều chai hơn miền nam ấm, thì tháng Ba trông nhẹ dù chẳng có mùa nào. So sánh một nơi với chính nó thì không rơi vào cái bẫy này. Đó cũng là ý của việc đo mẫu chuẩn trước và sau nước cam (@fig:awt-ratio-against-a-standard).

Những lí do cho làn sóng là của chúng tôi. Bảng cho thấy *có* một làn sóng, và không nói *vì sao*.

## Thay đổi một điều

- Làm bước 8 cho một bang ở miền nam, ví dụ Florida, và cho một bang ở miền bắc. Làn sóng có cao như nhau không?
- Vẽ delta của hydrogen theo delta của oxygen cho mọi mẫu, và tìm bốn mẫu nằm xa đường thẳng của @fig:awt-two-heavy-atoms. Bạn có bỏ chúng ra khỏi trung bình không? Chương 10 có lời khuyên cho câu hỏi này.
- Lấy một con sông có nhiều mẫu và vẽ nó qua các năm. Bạn thấy mùa trong đó, hay chỉ thấy độ phân tán?
