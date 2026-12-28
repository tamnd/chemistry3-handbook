---
title: Khi tia gặp vật chất
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/index.md
source_hash: 73e40da1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hạt alpha rời hạt nhân radon (rađon) với tốc độ 16 000 km trong một giây. Cứ đà ấy thì sau hai giây rưỡi nó đã đi hết một vòng quanh Trái Đất. Một tờ giấy viết chặn được nó. Một photon của caesium-137 (xesi) mang năng lượng ít hơn tám lần. Nó đi xuyên qua một cuốn sách dày, qua mặt bàn dưới cuốn sách, và qua bàn tay bạn dưới mặt bàn. *Vì sao kẻ mạnh hơn lại dễ chặn đến thế?*

::: figure fig:rys-opening {fig=p10-05-opening-paper-stops-the-fast-one width=1}
Hai tia và những gì chắn đường chúng. Hạt alpha kết thúc bên trong tờ giấy. Trong số các photon, chừng sáu trên mười ló ra bên dưới bàn tay. Hình vẽ của chúng tôi, không theo tỉ lệ.
:::

Chữ "mạnh" đã đánh lừa chúng ta. Một tia không khoan qua tường như mũi khoan. Nó gặp các nguyên tử, hết cái này đến cái khác, và điều đáng kể là nó trả bao nhiêu lần, mỗi lần bao nhiêu. Hạt alpha trả một chút ở *mỗi* nguyên tử trên đường, và sau một trăm nghìn lần trả thì nó không còn gì. Photon thì không trả gì cả trong suốt một quãng dài, rồi trả nhiều trong một lần. Chuyện ấy xảy ra ở đâu là do ngẫu nhiên.

Vậy trong chương này có hai kiểu kết thúc. Một hạt có điện tích thì có *quãng chạy*: quá chỗ ấy thì không còn gì. Một chùm photon thì không có. Nó yếu dần, mất cùng một phần trong mỗi lớp dày bằng nhau, và không bao giờ hết. Chiếc đồng hồ của Chương 3 quay lại ở đây, với xentimét thay cho năm.

::: figure fig:rys-three-views {fig=p10-05-three-views-a-shield width=1}
Ba cách nhìn một lớp chắn. Bên trái là một nguồn, một lớp chắn và một máy đếm. Ở giữa là vài nguyên tử của lớp ấy, với một hạt alpha đang chậm lại và những photon đi qua hoặc kết thúc. Bên phải là phần còn lại của mỗi chùm ở từng độ sâu.
:::

Một lời dặn trước khi bắt đầu. Không có gì trong chương này là lời chỉ dẫn. Chúng ta tính với các con số lấy từ bảng, và không ai phải cầm đến một nguồn nào. Lớp chắn ở nơi làm việc do những người đã qua đào tạo tính, và họ chịu trách nhiệm về nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói một tia làm gì với một nguyên tử trên đường đi, và để lại sau lưng bao nhiêu cặp ion;
- so sánh alpha, beta và gamma qua đường đi của chúng, và nói mỗi tia kết thúc ở đâu;
- nói vì sao lớp đầu tiên chắn tia beta phải là một lớp nhẹ;
- tính phần còn lại của một chùm tia sau một lớp chắn, và đọc lớp giảm nửa từ một đường thẳng;
- kể ba cách kết thúc của một photon, và tìm ra hai cách trong một phổ;
- nói khoảng cách, thời gian và lớp chắn làm được gì, từng thứ riêng lẻ và cả ba cùng nhau.

## Bạn đã sẵn sàng chưa?

1. Một electronvôn là bao nhiêu jun, và năng lượng của một photon ánh sáng lục là bao nhiêu eV?
2. Muốn rút một electron ra khỏi một phân tử nitrogen (nitơ) thì tốn bao nhiêu: khoảng 0,03 eV, khoảng 3 eV hay khoảng 16 eV?
3. Trong 1000 hạt nhân, mỗi giờ có một phần mười phân rã. Sau ba giờ còn lại bao nhiêu? Không phải là 700.
4. "Bị chiếu xạ" và "bị nhiễm phóng xạ" khác nhau thế nào?
5. Một dung dịch cho một phần mười ánh sáng đi qua. Bạn đặt thêm phía sau một cuvet nữa đựng cùng dung dịch ấy. Bao nhiêu ánh sáng qua được cả hai?

Ở câu 1 là $1{,}602\times10^{-19}$ J, và photon lục có hơn 2 eV một chút (@law:lin-photon). Ở câu 2 là 16 eV: phân tử giữ các electron của nó với những cái giá cỡ mười electronvôn (@sec:pul-ladder). Ở câu 3 là $1000\times0{,}9^3 = 729$. Mỗi giờ mất đi cùng một *phần*, chứ không phải cùng một số lượng (@law:clk-exponential). Ở câu 4, một vật bị chiếu xạ là vật đã có tia chạm tới, còn vật bị nhiễm phóng xạ thì có chất phóng xạ ở trên nó hoặc trong nó (@def:dec-contamination). Ở câu 5 là một phần trăm (@law:bee-beer-lambert). Nếu bạn viết 700 ở câu 3, hay một phần hai mươi ở câu 5, hãy đọc lại định luật tương ứng. Chương này đứng trên hai định luật ấy.

## Dự đoán

Một chùm hẹp photon của technetium-99m, mỗi photon 140,5 keV, gặp mười xentimét nước. Phần nào của chùm ló ra ở phía bên kia như thể trên đường chẳng có gì: không còn gì, khoảng một phần năm, hay gần như tất cả? Hãy viết ra dự đoán của bạn và một lí do. Câu trả lời nằm ở @sec:rys-half-layer.
