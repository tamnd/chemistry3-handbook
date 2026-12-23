---
title: Ba lỗi với các mã
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/07-wrong-about-codes.md
source_hash: 1efe3dfd
translator: agent:vi-2026-12
reviewed_by: ""
---

Có ba ý nghĩ về các mã này nghe thì đúng mà làm người ta mất thì giờ. Thầy cô nào cũng gặp chúng, nhưng chúng tôi đã tìm mà không thấy nghiên cứu nào đếm chúng. Vì vậy chúng tôi không nói chúng hay gặp đến mức nào. Hãy trả lời từng câu hỏi trước khi đọc tiếp.

::: misconception mis:smi-one-line (Một phân tử, một SMILES?)
Hai học sinh nộp dòng của propan-2-ol. Một bạn viết `CC(O)C`, bạn kia viết `OC(C)C`. Trong sách của cô giáo là `CC(C)O`. Trong ba dòng có mấy dòng sai?

Không dòng nào. Một cái tên như propan-2-ol được đặt sao cho chỉ có một, nên người ta dễ nghĩ rằng dòng cũng thế. Nhưng quy tắc của @def:smi-smiles chỉ cho cách viết, không cho chỗ bắt đầu. Propan-2-ol có sáu dòng không có kí tự thừa, còn aspirin có 304.

Cái duy nhất là dòng *chính tắc*, và cũng chỉ duy nhất trong một chương trình (@sec:smi-many). Vậy khi hai dòng khác nhau, bạn chưa biết được gì. Hãy vẽ cả hai, hoặc đưa cả hai cho cùng một chương trình rồi so kết quả.
:::

::: misconception mis:smi-key-back (Có đọc ngược được một khoá không?)
Một lời nhắn chỉ có MWOOGOJBHIARFG-UHFFFAOYSA-N. Bạn có bút chì và không có mạng. Bạn vẽ được gì?

Không vẽ được gì cả. Bạn nói được rằng nguồn đã không ghi tay, và InChI ấy không thêm hay bớt $\ce{H+}$ nào. Hết. Có mạng thì chỉ một giây là bạn ra vanillin, và trông cứ như có ai đã đọc được khoá. Thật ra trước đó đã có người làm khoá của vanillin rồi ghi vào một danh sách.

Bạn chứng minh được rằng sẽ không bao giờ có chương trình nào đọc được khoá. Hãy lấy một mạch 80 carbon. Mỗi carbon trong 78 carbon nằm giữa hai đầu mang một nhóm methyl hoặc không, và như thế có $2^{78}$ kiểu. Một phân tử có thể đọc từ cả hai đầu, nên nó được đếm nhiều nhất hai lần, và có ít nhất $2^{77}$ phân tử khác nhau. Phần đầu của khoá chỉ có chỗ cho $2^{65}$ (@sec:smi-chance). Vậy phải có những phần đầu thuộc về hơn bốn nghìn mạch như thế cùng một lúc, và nhìn các chữ cái thì không ai biết đó là mạch nào.

Nếu bạn muốn người khác *vẽ* phân tử của bạn, hãy gửi một SMILES hoặc một InChI. Khoá dành cho người đã có danh sách.
:::

::: misconception mis:smi-cas (Số CAS cho biết gì về phân tử?)
Stearic acid, có trong xà phòng và nến, mang số 57-11-4. Urea, một loại phân bón, mang số 57-13-6 [@pubchem2026]. Hai chất này có gì chung?

Trong phân tử thì bạn không tìm thấy gì. Hai số gần nhau vì hai chất vào sổ gần nhau, như hai người đứng gần nhau trong hàng chờ. Bây giờ xét chiều ngược lại. Hai tay của carvone, bạc hà lục và caraway, giống nhau đến mức hai chất không thể giống nhau hơn được nữa. Vậy mà số của chúng là 6485-40-1 và 2244-16-8.

Cũng có những dãy trông như có hệ thống. Propan-2-ol có số 67-63-0 và acetone có số 67-64-1, cả hai đều là dung môi có ba carbon. Có lẽ ngày trước cả một danh sách dung môi đã đến cùng một lúc. Dù vậy, con số không nói điều đó. Nó chỉ có một chữ số mà bạn tính ra được, là chữ số cuối, và chữ số ấy để kiểm tra bạn gõ có đúng không (@sec:smi-cas).
:::
