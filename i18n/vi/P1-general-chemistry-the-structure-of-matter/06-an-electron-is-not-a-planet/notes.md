---
title: Cùng trao đổi, và ghi chú
source: content/P1-general-chemistry-the-structure-of-matter/06-an-electron-is-not-a-planet/notes.md
source_hash: ef4f076b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cùng trao đổi

1. Hai electron rời cùng một nguồn theo cùng một cách, thế mà rơi xuống hai chỗ khác nhau. Có nhất thiết phải có một lí do cho sự khác nhau ấy, một lí do ta chưa biết? Hay một việc có thể xảy ra mà không có lí do? Những người hiểu biết hơn chúng ta nhiều đã tranh luận về điều này suốt một trăm năm.
2. Một người bạn nói: "Electron có đường đi. Chỉ là các bạn không đo được thôi." Người ấy phải cho bạn thấy điều gì thì bạn mới tin? Còn bạn phải cho người ấy thấy điều gì?
3. Bản tin thời tiết nói "khả năng mưa 30 phần trăm". Xác suất trong $\psi^2$ có cùng loại với xác suất ấy không?
4. Nhà trường nên dạy các vòng tròn của Bohr trước, hay nên bắt đầu từ đám mây? Giờ bạn đã thấy cả hai. Thứ tự nào hẳn đã giúp bạn nhiều hơn?

## Con số đúng, lí do sai {#sec:orb-wrong-reason}

Khi Otto Stern và Walther Gerlach lập kế hoạch, có ba lời dự đoán cho chùm bạc. Nếu nguyên tử giống những kim la bàn thì sẽ có một vết rộng. Arnold Sommerfeld có lẽ nghĩ đến ba chùm. Niels Bohr thì đã nói là hai. Tấm kính cho thấy hai, thế là ai cũng cho rằng Bohr đúng, và không ai hỏi lí do của ông. Gerlach gửi cho ông một tấm bưu thiếp có ảnh chụp tấm kính, và viết rằng lí thuyết của ông đã được xác nhận [@schmidtbocking2016, p. 14].

Nhưng Bohr nghĩ đến vòng tròn mà electron ngoài cùng chạy trên đó, và những cách vòng ấy có thể đứng trong từ trường. Không có vòng tròn nào cả, và trong bạc, electron ấy có $\ell = 0$. Orbital của nó không tạo ra nam châm nào. Nam châm ở đây là spin, mà năm 1922 chưa ai biết đến spin. Hai chùm thì có thật, còn lời giải thích thuộc về một con số khác.

Không phải ai cũng yên tâm. Năm 1961, Stern nói rằng hồi ấy ông không hiểu nổi kết quả này. Muốn hiểu thì cần hai điều lúc đó chưa có: thuyết lượng tử mới, và electron như một nam châm [@schmidtbocking2016, p. 15].

Hãy nhớ câu chuyện này cho đến ngày kết quả của chính bạn khớp với một lời dự đoán. Một con số khớp chưa làm cho lí thuyết thành đúng. Hãy hỏi xem lí thuyết còn nói gì nữa, và đem cả điều đó ra thử.

## Hai con số cho hydrogen {#sec:orb-two-numbers}

Trong Chương 5, mức thấp nhất của hydrogen đo được là $-13{,}598$ eV. Nếu đặt các hằng số vào lí thuyết của chương này, với một hạt nhân không nhúc nhích được, bạn sẽ có $-13{,}606$ eV. Chỗ chênh lệch này không phải là sai số của phép đo. Hạt nhân chỉ nặng gấp 1836 lần electron, và nó có chuyển động một chút. Điều đó làm mức thay đổi theo hệ số $1/(1 + 1/1836)$, tức là cao lên một chút, và $13{,}606/1{,}000545 = 13{,}598$. Cả hai con số đều dùng được, và bạn phải nói rõ mình dùng số nào.

Còn một điều nhỏ nữa. Chúng tôi đã nói rằng trong hydrogen, mọi orbital có cùng $n$ thì có cùng năng lượng. Khi lí thuyết tính cả spin và tốc độ của electron, mức $n = 2$ tách thành những phần cách nhau 0,00005 eV. Đó là một phần 200 000 của quãng từ mức thứ nhất lên mức thứ hai. Với hình dạng của bảng tuần hoàn thì điều này không đáng kể.

## Gieo một chấm như thế nào {#sec:orb-how-to-throw-a-dot}

Bạn có thể tạo ra đám mây của 1s ở nhà, bằng bất cứ chương trình nào cho được số ngẫu nhiên. Sau đây là một cách làm, và nó chỉ dùng đến mật độ.

1. Lấy một khối lập phương quanh hạt nhân, cạnh 600 pm. Chọn ngẫu nhiên một chỗ trong đó, bằng ba số ngẫu nhiên cho ba chiều.
2. Tính khoảng cách $r$ từ chỗ ấy đến hạt nhân, rồi tính con số $\mathrm{e}^{-2r/a_0}$. Nó nằm giữa 0 và 1.
3. Lấy số ngẫu nhiên thứ tư, giữa 0 và 1. Nếu nó nhỏ hơn con số ở bước 2 thì vẽ một chấm. Nếu không thì bỏ chỗ ấy đi.
4. Làm lại từ đầu.

Phần lớn các chỗ sẽ bị bỏ đi, vì khối lập phương có nhiều khoảng mà ở đó đám mây rất thưa. Hãy đếm các chấm còn lại trong vòng 53 pm. Với vài nghìn chấm, bạn sẽ được gần 32 phần trăm. Với 2s, ở bước 2 hãy dùng $(2 - x)^2\,\mathrm{e}^{-x}/4$ với $x = r/a_0$, và lấy khối lập phương cạnh 2000 pm.

## Đọc thêm

- Trong bài diễn từ Nobel của mình, Max Born kể bình phương của sóng đã trở thành xác suất như thế nào, và Einstein có liên quan gì đến chuyện ấy [@born1954].
- Louis de Broglie kể vì sao các số nguyên làm ông nghĩ đến sóng [@broglie1929]. Wolfgang Pauli kể ông tìm ra con số thứ tư như thế nào, và suốt bao lâu ông không ưa hình ảnh electron tự quay [@pauli1946].
- Bài báo về từng electron một đi qua hai khe thì ngắn, và các hình của nó rất đáng xem [@bach2013].
- *Chemical Principles* trình bày các orbital ở trình độ của tập này, với nhiều bài tập hơn hẳn [@atkins2016].
