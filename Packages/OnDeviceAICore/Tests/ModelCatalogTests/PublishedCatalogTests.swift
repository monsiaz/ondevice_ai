import Foundation
import ModelCatalog
import Testing

struct PublishedCatalogTests {
    private static let data = URL(filePath: #filePath)
        .deletingLastPathComponent().deletingLastPathComponent().deletingLastPathComponent()
        .deletingLastPathComponent().deletingLastPathComponent()
        .appending(path: "data")

    private func publishedCatalog() throws -> Catalog {
        try decodeCatalog(Data(contentsOf: Self.data.appending(path: "catalog.json")))
    }

    @Test func `the catalog published in data passes every validation rule`() throws {
        let catalog = try publishedCatalog()
        #expect(catalog.models.count >= 15)
        #expect(catalog.devices.contains { $0.kind == .iphone })
        #expect(catalog.devices.contains { $0.kind == .ipad })
    }

    /// The headroom leaves room for the system and for chats longer than the benchmark prompts.
    @Test func `every published model requires at least one and three quarters of its measured peak memory`() throws {
        for model in try publishedCatalog().models {
            #expect(model.minimumMemoryBytes * 4 >= model.benchmark.peakMemoryBytes * 7, "\(model.id)")
        }
    }

    /// A device reports a little less memory than its nominal size, so a requirement must not sit just under one.
    @Test func `no memory requirement sits within a tenth of a device memory size`() throws {
        let catalog = try publishedCatalog()
        for model in catalog.models {
            for memoryGB in Set(catalog.devices.map(\.memoryGB)) where memoryGB >= 4 {
                let nominal = Int64(memoryGB) * 1_000_000_000
                let borderline = (nominal * 9 / 10 + 1) ... nominal
                #expect(!borderline.contains(model.minimumMemoryBytes), "\(model.id) on \(memoryGB) GB")
            }
        }
    }

    @Test func `every published speed of the published catalog names a listed device and a listed source`() throws {
        let catalog = try publishedCatalog()
        for model in catalog.models {
            for published in model.publishedSpeeds {
                #expect(catalog.devices.contains { $0.name == published.device }, "\(model.id) \(published.device)")
                #expect(
                    catalog.speedSources.contains { $0.name == published.source },
                    "\(model.id) \(published.source)"
                )
            }
        }
    }

    /// An estimate stands on published measurements of small models; a figure outside their range is a bug.
    @Test func `every published estimate stays between 5 and 400 tokens per second`() throws {
        let catalog = try publishedCatalog()
        for chip in catalog.chips {
            guard let speed = chip.speed else { continue }
            for tokensPerSecond in catalog.models.compactMap(speed.tokensPerSecond) {
                #expect((5 ... 400).contains(tokensPerSecond), "\(chip.name)")
            }
        }
    }
}
