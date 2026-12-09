workspace "Service Request Portal" "Synthetic C4 example" {
    model {
        analyst = person "Service Analyst" "Reviews aggregate service-request totals."
        portal = softwareSystem "Request Portal" "Records service requests." {
            web = container "Portal" "Records requests and prepares aggregate reports." "Web application"
            store = container "Request Store" "Stores requests and status history." "Database"
        }
        analytics = softwareSystem "Reporting" "Stores approved aggregates."
        analyst -> web "Reviews daily totals"
        web -> store "Reads requests and status history"
        web -> analytics "Sends approved daily aggregates"
    }
    views {
        systemContext portal "RequestContext" {
            include *
            autoLayout lr
        }
        container portal "RequestContainers" {
            include *
            autoLayout lr
        }
    }
}
