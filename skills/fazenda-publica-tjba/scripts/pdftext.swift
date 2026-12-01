import Foundation
import PDFKit
let path = CommandLine.arguments[1]
guard let doc = PDFDocument(url: URL(fileURLWithPath: path)) else { print("ERR: cannot open"); exit(1) }
print(doc.string ?? "")
