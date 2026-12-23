import Foundation

public struct CatalogModel: Sendable, Equatable {
    public let name: String
    public let downloadBytes: Int64
    public let minimumMemoryBytes: Int64

    public init(name: String, downloadBytes: Int64, minimumMemoryBytes: Int64) {
        self.name = name
        self.downloadBytes = downloadBytes
        self.minimumMemoryBytes = minimumMemoryBytes
    }
}

public enum ModelFit: Sendable, Equatable {
    case fits
    case needsMoreMemory(missingBytes: Int64)
    case needsMoreStorage(missingBytes: Int64)
}

public struct Device: Sendable {
    public let memoryBytes: Int64
    public let freeStorageBytes: Int64

    public init(memoryBytes: Int64, freeStorageBytes: Int64) {
        self.memoryBytes = memoryBytes
        self.freeStorageBytes = freeStorageBytes
    }

    // A phone sold with 8 GB reports a little less, so the comparison uses the size it was sold with.
    var nominalMemoryBytes: Int64 {
        let gibibyte: Int64 = 1 << 30
        return (memoryBytes + gibibyte - 1) / gibibyte * gibibyte
    }

    public func fit(of model: CatalogModel) -> ModelFit {
        if model.minimumMemoryBytes > nominalMemoryBytes {
            return .needsMoreMemory(missingBytes: model.minimumMemoryBytes - nominalMemoryBytes)
        }
        if model.downloadBytes > freeStorageBytes {
            return .needsMoreStorage(missingBytes: model.downloadBytes - freeStorageBytes)
        }
        return .fits
    }

    /// The largest download that fits.
    public func recommended(from catalog: [CatalogModel]) -> CatalogModel? {
        catalog
            .filter { fit(of: $0) == .fits }
            .max { $0.downloadBytes < $1.downloadBytes }
    }
}
