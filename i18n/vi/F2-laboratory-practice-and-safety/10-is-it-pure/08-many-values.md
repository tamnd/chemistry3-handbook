---
title: Một chất rắn, nhiều giá trị
source: content/F2-laboratory-practice-and-safety/10-is-it-pure/08-many-values.md
source_hash: 26351768
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một máy tính có bảng tính, hoặc một cái bút chì và một cái thước. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do chúng tôi tính bằng một chương trình.

## Câu hỏi

Bạn tra điểm nóng chảy của một chất rắn ở mười chỗ và thấy mười con số. Con số nào đúng? Trước khi trả lời, hãy nhìn chính các con số ấy. Có những chất rắn mà mọi nguồn đều khớp nhau, và có những chất thì không.

::: lab lab:mel-many-values (Sáu chất rắn màu trắng trong 75 nguồn) {kind=data data=melting-points}

Thư mục `data/F2/melting-points/` có 75 điểm nóng chảy đã in của sáu chất rắn màu trắng. Mỗi dòng ghi tên danh sách, cuốn sách hoặc danh mục mà giá trị ấy lấy ra. Hai bộ sưu tập đã gom chúng lại: một bộ do ba nhà hoá học đưa ra cho mọi người dùng tự do năm 2014 [@bradley2014], và các trang của PubChem [@pubchem2026]. Dưới đây là tóm tắt những gì các dòng ấy nói.

| Chất rắn | Số giá trị | Mọi giá trị, °C |
| --- | --- | --- |
| benzoic acid | 19 | 122 bảy lần; 122,35 hai lần; 122,4 năm lần; 122,5; 123 ba lần; "121,5 đến 123,5" |
| cinnamic acid | 6 | 133 năm lần; 135 |
| urea | 9 | 132,7 bốn lần; 134; 135; 136; "132 đến 135"; "132,7 đến 135" |
| aspirin | 18 | 135 mười ba lần; 138; 138,5; 139; 142 hai lần |
| salicylic acid | 18 | 157 hai lần; 157,2; 158 bốn lần; 159 bảy lần; 159,5; 160; 161 hai lần |
| sucrose | 5 | 185,5; 188; "160 đến 186" ba lần |

**Việc của bạn.**

1. **Vẽ chúng ra.** Mỗi chất rắn một đường chia độ, mỗi giá trị một chấm. Một khoảng thì vẽ thành một thanh.
2. **Cách nhau bao xa?** Với mỗi chất rắn, hãy ghi con số thấp nhất và con số cao nhất. Xếp sáu chất theo khoảng cách giữa hai số ấy.
3. **Vì sao lại là hai chất này?** Hai chất rắn ở cuối danh sách của bạn có một điểm chung, và bạn đọc được đó là gì ở @sec:mel-break. Hãy xem cả cột `words` của tệp.
4. **Mười ba chọi năm.** Với aspirin, 13 nguồn ghi 135 °C, và năm nguồn ghi một giá trị cao hơn. 135 °C có đúng vì nó chiếm đa số không? Hãy nhìn tên của các nguồn.
5. **Một con số lạ.** Ba dòng của aspirin ghi "275 °F". Hãy tự đổi 135,0 °C ra °F. Bạn biết thêm được gì về cách con số này ra đời?
6. **Ống của chính bạn.** Một chất rắn màu trắng nóng chảy ở 157 đến 158 °C trong khối của bạn. Bảng ghi 159 °C cho salicylic acid. Hãy kể hai lí do vì sao chất rắn vẫn có thể là salicylic acid, và thí nghiệm phân xử được chuyện này.

:::

## So sánh

Hãy tự làm trước đã.

- **Thứ tự.** Benzoic acid và cinnamic acid trải ra trên 2 độ, urea và salicylic acid trên 4 độ, aspirin trên 7 độ, và sucrose trên 28 độ. Hình vẽ của chúng nằm ở @fig:mel-lab-six-solids.

::: figure fig:mel-lab-six-solids {fig=f2-10-lab-six-solids width=1}
75 giá trị đã in của sáu chất rắn. Chấm là một con số, và thanh là một khoảng đã in. Các giá trị được làm tròn đến từng độ, và những giá trị bằng nhau thì xếp chồng lên nhau. Số liệu: [@bradley2014; @pubchem2026].
:::

- **Hai chất bị gãy.** Aspirin và sucrose đều phân huỷ ở chính nhiệt độ mà chúng nóng chảy. Ba dòng của sucrose ghi "decomposes" (phân huỷ), và một dòng của aspirin ghi "rapid heating" (đun nhanh). Một nguồn như thế in ra số nào thì còn tuỳ người ta đã đun nhanh đến đâu.
- **Đa số.** Mười ba phiếu không phải là mười ba lần đo. Hai trong các nguồn ấy nêu tên Merck Index, một cuốn sổ tay của các nhà hoá học, và những nguồn khác là các cơ sở dữ liệu, mà chúng cũng phải lấy giá trị ở đâu đó. Từ cái bảng thì không ai biết được bao nhiêu người đã tự mình làm aspirin nóng chảy. Không phải vì thế mà năm giá trị cao hơn là sai. Một hãng làm máy đo được lúc bắt đầu nóng chảy ở 138,5 °C, với 7 °C mỗi phút [@netzsch135].
- **275 °F.** $135{,}0 \times 1{,}8 + 32 = 275{,}0$, không lẻ chút nào. Đó vẫn là con số 135 °C, chỉ khoác một cái áo khác. Ai đếm các nguồn thì đã đếm nó ba lần.
- **Ống của chính bạn.** Nhiệt kế của bạn có thể chỉ thấp đi một độ, và chính các giá trị trong bảng đã chạy từ 157 đến 161 °C. Một ống salicylic acid lấy từ một lọ tốt trong cùng một khối, và ống thứ ba đựng hỗn hợp, sẽ phân xử.

**Bạn kết luận được gì?** Các giá trị phân tán ra sao cho bạn biết đôi điều về chất rắn, và đôi điều về những người chép lại. Khi ghi một điểm nóng chảy cho người khác, hãy cho họ khoảng nóng chảy, tốc độ đun và số mà nhiệt kế chỉ với một chất rắn đã biết. Khi ấy con số của bạn là một phép đo, không phải một lá phiếu.

## Thay đổi một điều

- Tệp `extract/count.csv` đếm toàn bộ 20 016 chất của bộ sưu tập mở theo từng bước 2 °C. Có bao nhiêu chất nóng chảy từ 156 đến dưới 162 °C? Chúng tôi đếm được 506. Vậy câu "nó nóng chảy như salicylic acid" nói được bao nhiêu?
- Hãy bỏ từng giá trị mà bạn tin là chép lại. Benzoic acid còn mấy giá trị, và chỗ giữa có xê dịch không?
- Hãy lấy điểm nóng chảy của nước đá từ ba nguồn: một cuốn sách giáo khoa, một trang web và nhãn của một cái nhiệt kế. Vì sao chúng khớp nhau đến thế?
