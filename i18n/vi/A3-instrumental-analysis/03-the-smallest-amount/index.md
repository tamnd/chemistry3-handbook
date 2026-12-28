---
title: Lượng nhỏ nhất
source: content/A3-instrumental-analysis/03-the-smallest-amount/index.md
source_hash: 8150ee85
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:det-opening {fig=a3-03-opening-not-detected width=1}
Một dòng của bản báo cáo, và cốc nước mà nó nói tới. Các hạt được vẽ to hơn thật rất nhiều. Các con số là của một mô hình.
:::

Một gia đình đưa nước máy nhà mình đi xét nghiệm. Một tuần sau, bản báo cáo nằm trên bàn bếp. Ở dòng manganese (mangan) có mấy chữ: *không phát hiện* (@fig:det-opening).

"Tốt rồi," một người nói. "Trong nước không có chất ấy."

Phòng thí nghiệm có nói thế không? Nó đưa một cốc nước vào một cái máy, và cái máy cho một con số. Cốc nào máy cũng cho một con số, và nó đã cho cốc này một con số. Rồi có người nhìn con số ấy và quyết định viết mấy chữ vào chỗ của nó. Con số ấy là bao nhiêu? Ai đã quyết định, và theo quy tắc nào? Và trong cốc vẫn có thể có bao nhiêu manganese?

Đây là câu hỏi thứ hai, và nó có vẻ chẳng liên quan gì đến câu thứ nhất. Hãy đặt hai mươi cốc nước máy thường trước điện thoại của bạn, hết cốc này đến cốc khác. Chụp mỗi cốc một tấm ảnh rồi đọc các giá trị. Bạn sẽ được hai mươi con số khác nhau, cho hai mươi lần cùng một thứ nước. Một số trong đó là cao nhất. Nó nhô lên một chút. Nếu không biết trước, bạn sẽ nói rằng trong cốc ấy có một vết màu.

Hai câu hỏi ấy là một. Ai muốn nói "không tìm thấy gì" thì trước hết phải biết cái *không có gì* trông ra sao. Nó không trông như số 0. Nó trông như hai mươi con số nằm thành một đống.

::: figure fig:det-three-views {fig=a3-03-three-views-limit width=1}
Ba cách nhìn một lượng vết. Bên trái: cốc nào không phải là nước thường? Ở giữa: vài hạt của chất ấy giữa rất nhiều hạt nước, không đúng tỉ lệ. Bên phải: các số đọc của cái không có gì, và các số đọc của một ít.
:::

## Mục tiêu

Sau chương này bạn có thể:

- vẽ độ phân tán của mẫu trắng và của một mẫu yếu, rồi đặt một cái vạch giữa chúng;
- nói một cái vạch báo động giả bao nhiêu lần và bỏ sót bao nhiêu lần;
- tính giới hạn phát hiện từ các mẫu trắng và một độ dốc, và nói bạn biết nó rõ đến đâu;
- viết ra một kết quả nằm dưới giới hạn mà không dùng số 0;
- nói vì sao muốn có một con số thì phải cần mười lần độ phân tán;
- tìm ra cái hộp nào của máy đặt ra giới hạn, và nói một giới hạn thấp hơn có đáng tiền không.

## Bạn đã sẵn sàng chưa?

Bạn cần đường cong hình chuông và các phần của nó (@mod:sca-bell), và độ dốc của một đường chuẩn (@eq:cal-line). Bạn đã gặp giới hạn phát hiện đầu tiên ở A1 (@def:cal-detection-limit), và gặp nhiễu ở @sec:noi-two-roofs.

1. Phần nào của các số đọc trong một đường cong hình chuông nằm cao hơn trung bình quá hai độ lệch chuẩn? Chỉ xét phía trên.
2. Một đường chuẩn tăng 4 đơn vị cho mỗi µg/L. Một số đọc cao hơn mẫu trắng 12 đơn vị. Trong nước có bao nhiêu?
3. Các số đọc đơn lẻ phân tán 2,0. Trung bình của bốn số phân tán bao nhiêu?
4. Một đồng xu rơi hai lần. Khả năng mặt ngửa hiện ra ít nhất một lần là bao nhiêu?

Các câu trả lời là: khoảng 2,5 phần trăm, một nửa của một phần hai mươi; 3 µg/L; 1,0; ba phần tư, vì "không lần nào ngửa" có xác suất $\frac12 \times \frac12$.

## Dự đoán

Bạn đặt ra một quy tắc. Mọi thứ nằm cao hơn trung bình của các mẫu trắng quá 1,645 độ lệch chuẩn thì gọi là tín hiệu. Rồi bạn đo thêm hai mươi mẫu trắng, và chẳng có gì trong mẫu nào cả. Khả năng quy tắc của bạn kêu "tín hiệu" ít nhất một lần là bao nhiêu?

- 5 phần trăm.
- 20 phần trăm.
- 64 phần trăm.

Hãy viết câu trả lời ra, kèm một câu nêu lí do. @sec:det-many-tests cho bạn biết.
