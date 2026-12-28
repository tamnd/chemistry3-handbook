---
title: Hình ảnh, dữ liệu và từ đây đi tiếp
source: content/Q1-quantum-chemistry/99-back/05-q1-credits.md
source_hash: 95cecda2
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hình ảnh

Trong tập này có một hình là ảnh chụp, và ảnh ấy do người khác chụp. Nó có một trang trong thư mục `photos` của kho, có ghi nguồn.

| Hình | Ai làm ra | Giấy phép | Ở đâu |
| ------------------------------ | -------------------- | ---------------- | ------------------ |
| Các vạch nhìn thấy được của hydrogen, 2009, giữ nguyên | Jan Homann | CC BY-SA 3.0 | @fig:hat-opening-four-colours |

Các chương trình của cuốn sách vẽ tất cả các hình khác, và chương trình nào cũng nằm trong thư mục `figs/Q1`. Khi chú thích nói một đám mây là do tính ra, chính chương trình đã tính nó. Khi chú thích nói "hình vẽ" hoặc "không theo tỉ lệ", hình chỉ để cho bạn thấy ý tưởng. Các chương trình có giấy phép MIT, và bạn được phép sửa chúng.

Phần lời có giấy phép CC BY-NC-SA 4.0: bạn được chia sẻ và sửa đổi, với điều kiện ghi rõ nguồn, không bán, và khi đưa cho người khác thì giữ nguyên các điều kiện này.

## Dữ liệu

Mỗi bộ số nằm trong `data/Q1`, kèm một chương trình nhỏ để lấy hoặc tính nó, một ghi chú về giấy phép, và một ghi chú về các sai số của nó. Cột giữa cho biết các con số do ai đó đo hay do một chương trình làm ra.

| Thư mục | Có gì bên trong | Nguồn |
| ------------------------ | ---------------------------------------- | ---------------------------- |
| `atoms-hf` | các nguyên tử từ hydrogen đến neon với một định thức, và các giá đo được của chúng | của chúng tôi; [@kramida2024] |
| `bonds-hf` | tám liên kết với một định thức và với nhiều hơn, bên cạnh các giá trị đo được | của chúng tôi; [@cox1989; @huberherzberg2026] |
| `co-lines` | các vạch của CO đang quay | [@jplco2026] |
| `cyanine-dyes` | màu của các thuốc nhuộm có chuỗi dài ngắn khác nhau | [@lakehead2013; @kuhn1949] |
| `diatomic-constants` | sự rung và sự quay của các phân tử hai nguyên tử | [@huberherzberg2026; @nistisotopes2015] |
| `h2-five-functions` | H₂ theo khoảng cách với năm hàm, và đường cong đã biết | của chúng tôi; [@pachucki2010] |
| `h2plus-exact` | H₂⁺ theo khoảng cách, đường cong chính xác và hai phỏng đoán | của chúng tôi, có so sánh với [@linstrom2026] |
| `heats-of-hydrogenation` | nhiệt mà các liên kết đôi toả ra khi phản ứng với hydrogen | [@linstrom2026] |
| `helium-like-ions` | giá của electron thứ nhất trong hai electron, từ helium đến calcium | [@kramida2024] |
| `hydrogen-lines` | các vạch của hydrogen và của deuterium | [@kramida2024; @codata2022] |
| `hydrogen-momentum` | electron của hydrogen nhanh đến mức nào | của chúng tôi |
| `integral-cards` | hai tấm thẻ của Chương 13 và các vòng | của chúng tôi |
| `ionization-energies` | giá của các electron, hết cái này đến cái khác | [@kramida2024] |
| `one-electron-ions` | các ion chỉ còn giữ một electron | [@kramida2024] |
| `soft-atoms` | mười nguyên tử nghiêng đi bao xa trong một trường | [@cccbdbpolarizability2026; @kramida2024] |
| `trial-energies` | hai dãy phỏng đoán đi dần xuống một giá trị đúng | của chúng tôi |

Hai bộ đến cùng với Tập P1 và nằm trong `data/P1`: `davisson-germer-1927`, một chùm electron bị bẻ cong, và `pachucki-2010`, đường cong đã biết của H₂. "Của chúng tôi" nghĩa là một chương trình của cuốn sách này đã tính các con số. Bạn có thể chạy lại, và thư mục cho biết chương trình cần gì. Một con số tính ra chỉ tốt bằng phương pháp của nó, và chú thích hoặc lời văn có nêu tên phương pháp.

Chúng tôi mang ơn rất nhiều những người giữ gìn các bảng về nguyên tử và phân tử. Thiếu các giá đo được của những ion, một nửa tập sách này sẽ là một câu chuyện không có gì để kiểm tra.

## Lời văn

Chương nào cũng kết thúc bằng phần ghi chú của mình, ở đó mỗi điều khẳng định hay mỗi câu chuyện có nguồn, rồi đến danh sách các tài liệu mà chương dẫn ra. Những ý nghĩ sai ở trong các khung lấy từ các nghiên cứu với sinh viên, khi có nghiên cứu như thế. Khung nào không có thì nói rõ điều ấy.

## Từ đây đi tiếp

Không phải tập nào ở sau những cánh cửa này cũng đã viết xong. Kế hoạch của bộ sách nằm ở github.com/tamnd/chemistry3-handbook, và ở đó có ghi tập nào đã sẵn sàng. @lab:mis-ten-questions cho bạn tập chọn.

- *Sáng thứ hai, tôi tính một phân tử thế nào?* Tập Q2, Hoá học tính toán, đưa một định thức vào công việc hằng ngày.
- *Nếu một định thức không đủ thì sao?* Tập Q3, Lí thuyết cấu trúc electron, kéo đứt các liên kết và đếm những gì còn thiếu.
- *Mật độ làm được việc ấy mà không cần hàm sóng không?* Tập Q4, Lí thuyết phiếm hàm mật độ, nói cách làm, và nói nó sai ở đâu.
- *Còn một cốc nước thì sao?* Tập Q5, Mô phỏng phân tử, cho nhiều phân tử chuyển động.
- *Phản ứng nhanh đến đâu?* Tập Q6, Lí thuyết tốc độ phản ứng và động lực học phi đoạn nhiệt, đi theo các hạt nhân qua ngọn đồi.
- *Điều gì giữ hai phân tử với nhau khi không có liên kết?* Tập Q7, Lực giữa các phân tử, bắt đầu ở chỗ @sec:nud-soft-hard kết thúc.
- *Ánh sáng nói gì về tất cả những điều ấy?* Tập P5, Phổ học phân tử, đọc các vạch.
- *Vì sao có những diện tích bằng không trước cả khi ta tính?* Tập F7, Đối xứng và lí thuyết nhóm trong hoá học, có một bảng cho việc này.

Hoặc bạn cầm bút chì lên. Hãy chọn một đường cong chưa ai cho bạn xem, và hỏi cái giá của nó. Câu trả lời nằm ở trên giá trị đúng, và giờ thì bạn biết vì sao.
