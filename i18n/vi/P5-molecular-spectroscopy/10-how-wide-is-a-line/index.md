---
title: Một vạch rộng bao nhiêu?
source: content/P5-molecular-spectroscopy/10-how-wide-is-a-line/index.md
source_hash: 60d83dad
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:wid-opening {fig=p5-10-opening-one-line-three-pressures width=1}
Một vạch của carbon monoxide ở ba áp suất. Quãng đường của ánh sáng như nhau trong cả ba. Tính từ vị trí, bề rộng và diện tích của vạch. Bề rộng lớn lên theo áp suất ra sao thì đã được đo [@swann2002], còn diện tích lấy từ một danh sách các vạch [@exomolco].
:::

Một mức thì sắc nét. Một vạch là hiệu của hai mức. Vậy một vạch lẽ ra phải có đúng một màu và không có bề rộng nào cả, như các vạch trong nhiều hình vẽ của tập này.

Bây giờ hãy nhìn một vạch thật. Năm 2002, hai người ở phòng thí nghiệm quốc gia của Hoa Kỳ công bố bề rộng của mười bốn vạch của carbon monoxide, mỗi vạch ở nhiều áp suất [@swann2002]. Hình trên cho thấy một trong số đó. Ở áp suất thấp, nó là một vết cắt mảnh và nông trong ánh sáng. Với lượng khí gấp mười, vết cắt sâu hơn. Với lượng khí gấp năm mươi, bạn nghĩ sẽ thấy một vết cắt sâu và đen, nhưng không phải thế. Vạch đã thôi sâu thêm. Nó đã trở nên *rộng*.

(Bạn đã gặp chất khí này trong Chương 1, và đây là lời cảnh báo về nó, một lần nữa: không ai nhìn thấy hay ngửi thấy carbon monoxide, nó giết người, và nhà nào có đốt một thứ gì đó thì cần có máy báo khí này [@epaco2026]. Trong chương này, nó chỉ là những con số trên giấy.)

Đổ lỗi về bề rộng cho cái máy thì dễ. Máy đúng là có làm nhoè, và @sec:wid-window nói về chuyện ấy. Nhưng ánh sáng trong phép đo này đến từ một tia laser hẹp hơn vạch rất nhiều. Cái bạn thấy ở đó là chính chất khí. Có điều gì đó trong chất khí làm cho màu của một phân tử không còn chính xác, và càng nhiều khí thì càng tệ.

Chương này hỏi điều gì đó là điều gì. Có bốn câu trả lời. Sóng ánh sáng có thể *bị cắt ngắn*. Phân tử có thể *bay*. Nó có thể *gặp* một phân tử khác. Và cái máy có thể *cùn*. Mỗi điều để lại dấu vết riêng, và khi bạn đã phân biệt được chúng, bề rộng thôi là một điều phiền toái. Nó cho bạn biết một trạng thái sống bao lâu, một chất khí nóng đến đâu, và áp suất cao bao nhiêu ở một nơi chưa ai từng đến.

Hãy bắt đầu với một thứ bạn nghe được.

::: figure fig:wid-short-ring {fig=p5-10-short-ring-wide-note width=1}
Một cái cốc đang ngân, và chính cái cốc ấy với một ngón tay đặt lên, theo ba cách nhìn: bạn làm gì, độ rung tắt đi ra sao, và trong âm thanh có những nốt nào. Tính cho một nốt 1000 Hz có độ rung giảm còn 1/e sau 0,5 s và sau 0,02 s.
:::

Một cái cốc không ai chạm vào thì ngân lâu, và nốt của nó là một đỉnh gọn gàng. Đặt một ngón tay lên, nốt ấy tắt ngay. Vẫn là cái cốc ấy, và đỉnh vẫn ở chỗ cũ. Nhưng bây giờ nó là một ngọn đồi rộng (@fig:wid-short-ring). Micrô không hỏng gì cả. *Một âm ngắn không có nốt chính xác.* (Bạn khoan thử. Bài thực hành trong @sec:wid-glass-question nói cái cốc nào thì an toàn và gõ vào nó ra sao.) Mục đầu tiên nói vì sao, và phần còn lại của chương là chuyện xảy ra khi các phân tử đóng vai ngón tay.

## Mục tiêu

Sau chương này, bạn có thể:

- đổi một thời gian sống thành một bề rộng, và một bề rộng thành một thời gian sống;
- tính bề rộng do chuyển động, từ một khối lượng và một nhiệt độ;
- nói áp suất cao hơn làm gì với độ sâu, bề rộng và diện tích của một vạch;
- nói khi nào cái máy rộng hơn vạch, và khi ấy con số nào vẫn còn đúng;
- với một chất khí cho trước, chọn ra lí do nào trong bốn lí do thắng.

## Bạn đã sẵn sàng chưa?

1. Độ rung của một nốt giảm theo $\mathrm{e}^{-t/\tau}$. Trong F1, Chương 10, bạn đã tìm bề rộng của đỉnh của nó, @eq:wav-width. Đỉnh ấy rộng bao nhiêu với $\tau$ = 0,1 s?
2. Trong cùng một căn phòng, tính trung bình thì phân tử nào nhanh hơn: phân tử hydrogen chloride (36 u) hay phân tử methane (16 u)? Nhanh hơn bao nhiêu lần?
3. Một ống lấy đi 90 phần trăm ánh sáng ở một màu. [[absorbance|Độ hấp thụ]] ở đó là bao nhiêu?
4. Một sóng trong một xentimét: đó là bao nhiêu héc?

Trả lời: $1/(\pi\times 0{,}1\ \mathrm{s})$ = 3,2 Hz; methane, nhanh hơn $\sqrt{36/16}$ = 1,5 lần, vì trung bình của $\tfrac12mv^2$ giống nhau với mọi phân tử (@eq:gas-kinetic); 1; và 29,98 GHz, vì $\nu = c\tilde\nu$. Nếu câu đầu tiên thấy lạ, hãy đọc lại @sec:wav-line. Mục ấy chỉ dài hai trang, và cả chương này đứng trên nó.

## Dự đoán

Một ống chứa một chất khí tinh khiết. Bạn nhìn vào giữa một vạch của nó, và ở đó thiếu 16 phần trăm ánh sáng. Bây giờ hãy hình dung trong cùng cái ống ấy có số phân tử gấp năm lần, vẫn của *cùng* chất khí, nên áp suất cao gấp năm lần.

Ở giữa vạch, bây giờ ánh sáng thiếu nhiều hơn, ít hơn hay vẫn thế? Hãy viết ra cùng với một câu bênh vực nó. Câu trả lời ở trong @sec:wid-middle-stays.
