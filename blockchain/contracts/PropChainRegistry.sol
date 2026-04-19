// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract PropChainRegistry {

    struct PropertyRecord {
        string propertyId;
        string owner;
        string hash;
        uint256 timestamp;
    }

    mapping(string => PropertyRecord) public records;

    function registerProperty(
        string memory propertyId,
        string memory owner,
        string memory hash
    ) public {
        records[propertyId] = PropertyRecord(
            propertyId,
            owner,
            hash,
            block.timestamp
        );
    }

    function getProperty(string memory propertyId)
        public
        view
        returns (PropertyRecord memory)
    {
        return records[propertyId];
    }
}